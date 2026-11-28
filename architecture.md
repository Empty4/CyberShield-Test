# Architecture Overview

## Infrastructure
Our backend is deployed on AWS infrastructure in eu-central-1 region.

### Network topology
- VPC: 10.0.0.0/16
- Public Subnet: 10.0.1.0/24 (load balancers)
- Private Subnet: 10.0.2.0/24 (application servers)
- DB Subnet: 10.0.3.0/24 (RDS instances)

### Key endpoints
- Public API: api.cybershield-test.local (behind CloudFront)
- Internal API: internal-api.cybershield-test.local
- Monitoring: grafana.cybershield-test.local
- Logs: kibana.cybershield-test.local

### Third-party integrations
- SendGrid (email delivery)
- AWS S3 (file storage)
- GitHub Enterprise (source control)
- Jira (issue tracking) at jira.cybershield-test.local
