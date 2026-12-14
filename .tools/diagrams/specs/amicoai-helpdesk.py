from svgdiagram import Flow, Stack, Timeline

PAGE = "work/infrastructure/amicoai-helpdesk.html"

arch = (
    Flow("amicoai-arch", "From a question to an answer, entirely on company hardware",
         "People ask from the employee portal, the IT console, the Windows desktop assistant or the ticket form. "
         "They sign in with Microsoft, search finds the right guides and past ticket fixes, and an AI gateway sends the "
         "question to the AmicoAI models on the DGX Spark cluster. Nothing leaves the company network.", cols=4)
    .node("emp", "Employee portal", "guides for employees", at=(0, 0), color="green")
    .node("it", "IT console", "expert answers, past fixes", at=(0, 1), color="blue")
    .node("app", "Desktop assistant", "Windows app on every PC", at=(0, 2), color="purple")
    .node("widget", "Ticket form", "help before submitting", at=(0, 3), color="grey")
    .node("api", "Helpdesk server", "Microsoft sign-in, roles, limits", at=(1, 1), span=2, color="orange")
    .node("search", "Search", "meaning + exact words, re-ranked", at=(2, 0), color="yellow")
    .node("know", "Knowledge", "guides, 6,000 approved fixes", at=(3, 0), color="yellow")
    .node("gw", "AI gateway", "order, limits, failover", at=(2, 2), color="blue")
    .node("dgx", "DGX Spark cluster", "AmicoAI 1.0, 2.0, Lite, Lite Plus", at=(3, 2), span=2, color="green")
    .node("admin", "Admin console", "monitor, Model Lab, reports", at=(2, 3), color="purple")
    .edge("emp", "api", exit="b", enter="t").edge("it", "api").edge("app", "api").edge("widget", "api", exit="b", enter="t")
    .edge("api", "search", exit="b", enter="t").edge("search", "know")
    .edge("api", "gw", exit="b", enter="t").edge("gw", "dgx").edge("admin", "gw", exit="l", enter="r")
)

stack = (
    Stack("amicoai-stack", "What each part of the system does",
          "Five layers, from the people asking to the hardware answering, all inside the company network.")
    .layer("People", ["Employees", "IT staff", "Administrators", "Ticket system"], "green")
    .layer("Apps", ["Employee portal", "IT console", "Desktop\nassistant", "Admin console"], "blue")
    .layer("Knowledge", ["Knowledge\nImport", "48,000 tickets\nreviewed", "Video to Guide", "Missing Guides"], "yellow")
    .layer("Answers", ["Hybrid search\n+ re-rank", "AI gateway", "AmicoAI 1.0\nand 2.0", "Model Lab"], "purple")
    .layer("Platform", ["DGX Spark\ncluster", "Microsoft\nsign-in", "Nightly backup\nand checks", "236 tests"], "orange")
)

timeline = (
    Timeline("amicoai-timeline", "Build status",
             "From the first helpdesk answers to AmicoAI 2.0 and more departments.")
    .phase("AmicoAI 1.0", "portal, IT console", "done")
    .phase("Knowledge", "48,000 tickets", "done")
    .phase("Desktop app", "Video to Guide", "done")
    .phase("AmicoAI 2.0", "Model Lab", "doing")
    .phase("Teams and HR", "more departments", "next")
)

DIAGRAMS = [arch, stack, timeline]
