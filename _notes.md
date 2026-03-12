# Task
[Complete the resume challenge](https://cloudresumechallenge.dev/docs/the-challenge/aws/#1-certification)

# Problems
 - Ran into problem with lambda@edge as cdn node could come from different region, and need to specifiy region to query dynamodb
 - Visitor Counter is increasing twice for each visit.  This was because the lambda_function_association was in the default cache behavior, instead of ordered cache behavior

# Choices
 - No ACM at this point in time 
 - Added WAF rule to restrict access to my personal ip



