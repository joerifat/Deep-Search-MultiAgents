import asyncio
from agents import Runner

from research_agents.planner_agent import planner_agent
from research_agents.search_agent import search_agent
from research_agents.writer_agent import writer_agent
from research_agents.evaluator_agent import evaluator_agent


class ResearchManager:

    MAX_REVISIONS = 2

    async def plan_searches(self, query):
        result = await Runner.run(planner_agent, query)
        return result.final_output

    async def search(self, item):
        result = await Runner.run(
            search_agent,
            f"Query: {item.query}\nReason: {item.reason}"
        )

        return result.final_output

    async def perform_searches(self, plan):
        tasks = [
            self.search(item)
            for item in plan.searches
        ]

        return await asyncio.gather(*tasks)

    async def write_report(self, query, search_results, feedback=""):
        result = await Runner.run(
            writer_agent,
            f"""
            Original question: {query}

            Research findings:
            {search_results}

            Evaluation feedback:
            {feedback}
            """
        )

        return result.final_output

    async def evaluate_report(self, query, report, search_results):
        result = await Runner.run(
            evaluator_agent,
            f"""
            Original question: {query}

            Research findings:
            {search_results}

            Report:
            {report.model_dump_json()}
            """
        )

        return result.final_output

    async def run(self, query):

        print("Planning searches...")
        plan = await self.plan_searches(query)

        print("Performing searches...")
        search_results = await self.perform_searches(plan)

        print("Writing report...")
        report = await self.write_report(query, search_results)

        for attempt in range(self.MAX_REVISIONS + 1):

            print("Evaluating report...")

            evaluation = await self.evaluate_report(
                query, report, search_results
            )

            if evaluation.approved:
                break

            if attempt == self.MAX_REVISIONS:
                break

            print("Improving report...")

            report = await self.write_report(
                query,
                search_results,
                evaluation.feedback
            )

        return report, evaluation