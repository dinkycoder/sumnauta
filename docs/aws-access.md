# What the AWS user needs

Checked on 30 December 2026 with read-only calls and one short test message to a model. Nothing was created.

| The project's AWS user can | It cannot yet |
| --- | --- |
| List Claude models available through Bedrock | Send a message to any model |
| List AgentCore agents and gateways (there are none) | See AgentCore memories |
| List log groups (there are none) | See or use Lambda, DynamoDB, S3, Step Functions, Cognito or CloudFormation |
| | See costs or budgets |

The right to create things was not tested, because a test that worked would have created something.

## For step 2, the first agent

**To run the agent and its tests**, the user needs this policy. Replace `ACCOUNT_ID` in the AWS console. Do not commit the number here.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "UseTwoClaudeModels",
      "Effect": "Allow",
      "Action": ["bedrock:InvokeModel", "bedrock:InvokeModelWithResponseStream"],
      "Resource": [
        "arn:aws:bedrock:us-east-1:ACCOUNT_ID:inference-profile/us.anthropic.claude-opus-5-5",
        "arn:aws:bedrock:us-east-1:ACCOUNT_ID:inference-profile/us.anthropic.claude-haiku-5-5",
        "arn:aws:bedrock:*::foundation-model/anthropic.claude-opus-5-5",
        "arn:aws:bedrock:*::foundation-model/anthropic.claude-haiku-5-5"
      ]
    }
  ]
}
```

This policy has not been tried. AWS may also ask the account's owner to accept the terms for each Claude model once.

**To put the agent online**, the user also needs to create resources. Rather than giving it broad powers, step 2 will start with a setup file that the account's owner runs once. It will create a deployment role that can touch only resources whose names start with `sumnauta`, and let the user hand work to that role.

**To protect the account**, the owner should set a monthly budget with an email alert before anything runs.
