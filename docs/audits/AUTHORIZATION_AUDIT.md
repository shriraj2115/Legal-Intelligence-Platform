# Authorization

Every implemented private route requires API authentication. Current organization membership scopes discovery and writes. An explicit assignment scopes matter retrieval, including for admins. Only advocates may create; the creator assignment and audit row commit together. There is no exposed role editing surface. Native tests check denied reads and writes, resource guessing, and loss of access on membership removal. Membership removal regression runs inside a rolled-back synthetic test transaction.
