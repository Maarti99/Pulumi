## Notatka

Ze względu na ograniczenia AWS Learner Lab i użycie nowszej wersji Pulumi zmieniłem:

* **Tworzenie bucketów S3 w zadaniach 2, 3 i 4:** Domyślny *aws.s3.Bucket* nie działał z powodu blokady SCP na *s3:GetBucketObjectLockConfiguration* i zwracał błąd *403 AccessDenied*. Zamiast tego same buckety były tworzone przez *aws.cloudformation.Stack* z użyciem *AWS::S3::Bucket*.
* **Ograniczenie liczby regionów w zadanich 3 i 4:** Na koncie w AWS Academy dostępne sa tylko regiony *us-east-1* oraz *us-west-2*, dlatego nie dodano trzeciego regionu.
* **Rola IAM dla funkcji Lambda w zadaniu 5:** Zamiast tworzyć nową rolę przez *aws.iam.Role*, funkcja korzysta z już istniejącej roli *LabRole*.
* **Odczyt logów z CloudWatch w zadaniu 5 – bonus:** W zainstalowanej wersji Pulumi polecenie *pulumi logs* służy do zarządzania lokalnymi logami zamiast pobierania logów z AWS, dlatego odczytałem je przez *aws logs tail*. Dodatkowo przy zapytaniach z tekstem w JSON-ie potrzebna była flaga *--cli-binary-format raw-in-base64-out*. Przy pustym JSON-ie nie trzeba było tego dodawać.

### Zadanie 1
```bash
(iac) marcin@marcin-ThinkPad-L14-Gen-1:~/Documents/MLOps/lab10$ pulumi preview
Previewing update (dev):
     Type                              Name             Plan       Info
     pulumi:pulumi:Stack               iac-dev                     
 ~   ├─ github:index:Repository        lab-repo         update     [diff: ~visibility]
 +   └─ github:index:BranchProtection  main-protection  create     

Outputs:
  + branch_protection_id: [unknown]
  + repo_url            : "https://github.com/Maarti99/pulumi-managed-repo"

Resources:
    + 1 to create
    ~ 1 to update
    2 changes. 2 unchanged

(iac) marcin@marcin-ThinkPad-L14-Gen-1:~/Documents/MLOps/lab10$ pulumi up
Previewing update (dev):
     Type                              Name             Plan       Info
     pulumi:pulumi:Stack               iac-dev                     
 ~   ├─ github:index:Repository        lab-repo         update     [diff: ~visibility]
 +   └─ github:index:BranchProtection  main-protection  create     

Outputs:
  + branch_protection_id: [unknown]
  + repo_url            : "https://github.com/Maarti99/pulumi-managed-repo"

Resources:
    + 1 to create
    ~ 1 to update
    2 changes. 2 unchanged

Do you want to perform this update? yes
Updating (dev):
     Type                              Name             Status           Info
     pulumi:pulumi:Stack               iac-dev                           
 ~   ├─ github:index:Repository        lab-repo         updated (4s)     [diff: ~visibility]
 +   └─ github:index:BranchProtection  main-protection  created (3s)     

Outputs:
  + branch_protection_id: "BPR_kwDOWTb7Ds4FPLjL"
  + repo_url            : "https://github.com/Maarti99/pulumi-managed-repo"

Resources:
    + 1 created
    ~ 1 updated
    2 changes. 2 unchanged

Duration: 9s
```

### Zadanie 2 - wersja, która nie działa
```bash
(iac) marcin@marcin-ThinkPad-L14-Gen-1:~/Documents/MLOps/lab10$ pulumi preview
Previewing update (dev):
     Type                                  Name                 Plan       
 +   pulumi:pulumi:Stack                   iac-dev              create     
 +   ├─ aws:s3:Bucket                      lab-bucket           create     
 +   ├─ aws:s3:BucketWebsiteConfiguration  website              create     
 +   ├─ aws:s3:BucketPublicAccessBlock     public-access-block  create     
 +   ├─ aws:s3:BucketObject                index-html           create     
 +   └─ aws:s3:BucketPolicy                bucket-policy        create     

Outputs:
    bucket_arn : [unknown]
    bucket_name: [unknown]
    website_url: [unknown]

Resources:
    + 6 to create

(iac) marcin@marcin-ThinkPad-L14-Gen-1:~/Documents/MLOps/lab10$ pulumi up
Previewing update (dev):
     Type                                  Name                 Plan       
 +   pulumi:pulumi:Stack                   iac-dev              create     
 +   ├─ aws:s3:Bucket                      lab-bucket           create     
 +   ├─ aws:s3:BucketObject                index-html           create     
 +   ├─ aws:s3:BucketPublicAccessBlock     public-access-block  create     
 +   ├─ aws:s3:BucketWebsiteConfiguration  website              create     
 +   └─ aws:s3:BucketPolicy                bucket-policy        create     

Outputs:
    bucket_arn : [unknown]
    bucket_name: [unknown]
    website_url: [unknown]

Resources:
    + 6 to create

Do you want to perform this update? yes
Updating (dev):
     Type                 Name        Status                  Info
 +   pulumi:pulumi:Stack  iac-dev     **creating failed**     1 error; 48 messages
 +   └─ aws:s3:Bucket     lab-bucket  **creating failed**     2 errors

Diagnostics:
  pulumi:pulumi:Stack (iac-dev):
    error: update failed
    .
    .
    .
      ┌─ ex2.py:4
     3│ 
    >4│ bucket = aws.s3.Bucket("lab-bucket",
     5│     tags={"Name": "pulumi-lab"}
      └─

Resources:
    + 1 created
    2 errored

Duration: 11s
```

### Zadanie 2 - wersja, która działa
```bash
(iac) marcin@marcin-ThinkPad-L14-Gen-1:~/Documents/MLOps/lab10$ pulumi preview
Previewing update (dev):
     Type                                  Name                 Plan       
 +   pulumi:pulumi:Stack                   iac-dev              create     
 +   ├─ aws:cloudformation:Stack           lab-bucket-stack     create     
 +   ├─ aws:s3:BucketPublicAccessBlock     public-access-block  create     
 +   ├─ aws:s3:BucketWebsiteConfiguration  website              create     
 +   ├─ aws:s3:BucketPolicy                bucket-policy        create     
 +   └─ aws:s3:BucketObject                index-html           create     

Outputs:
    bucket_arn : [unknown]
    bucket_name: [unknown]
    website_url: [unknown]

Resources:
    + 6 to create

(iac) marcin@marcin-ThinkPad-L14-Gen-1:~/Documents/MLOps/lab10$ pulumi up
Previewing update (dev):
     Type                                  Name                 Plan       
 +   pulumi:pulumi:Stack                   iac-dev              create     
 +   ├─ aws:cloudformation:Stack           lab-bucket-stack     create     
 +   ├─ aws:s3:BucketPublicAccessBlock     public-access-block  create     
 +   ├─ aws:s3:BucketWebsiteConfiguration  website              create     
 +   ├─ aws:s3:BucketPolicy                bucket-policy        create     
 +   └─ aws:s3:BucketObject                index-html           create     

Outputs:
    bucket_arn : [unknown]
    bucket_name: [unknown]
    website_url: [unknown]

Resources:
    + 6 to create

Do you want to perform this update? yes
Updating (dev):
     Type                                  Name                 Status              
 +   pulumi:pulumi:Stack                   iac-dev              created (28s)       
 +   ├─ aws:cloudformation:Stack           lab-bucket-stack     created (19s)       
 +   ├─ aws:s3:BucketPublicAccessBlock     public-access-block  created (1s)        
 +   ├─ aws:s3:BucketWebsiteConfiguration  website              created (1s)        
 +   ├─ aws:s3:BucketPolicy                bucket-policy        created (0.72s)     
 +   └─ aws:s3:BucketObject                index-html           created (0.69s)     

Outputs:
    bucket_arn : "arn:aws:s3:::lab-bucket-stack-008fbf1-labbucket-plrnslfl8f8k"
    bucket_name: "lab-bucket-stack-008fbf1-labbucket-plrnslfl8f8k"
    website_url: "lab-bucket-stack-008fbf1-labbucket-plrnslfl8f8k.s3-website-us-east-1.amazonaws.com"

Resources:
    + 6 created

Duration: 30s
```

### Zadanie 3 - wersja, która działa
```bash
(iac) marcin@marcin-ThinkPad-L14-Gen-1:~/Documents/MLOps/lab10$ pulumi up --yes
Previewing update (dev):
     Type                                    Name                  Plan       
 +   pulumi:pulumi:Stack                     iac-dev               create     
 +   ├─ pulumi:providers:aws                 provider-us-east-1    create     
 +   ├─ aws:cloudformation:Stack             bucket-us-east-1      create     
 +   ├─ pulumi:providers:aws                 provider-us-west-2    create     
 +   ├─ aws:s3:BucketVersioning              versioning-us-east-1  create     
 +   ├─ aws:s3:BucketLifecycleConfiguration  lifecycle-us-east-1   create     
 +   ├─ aws:cloudformation:Stack             bucket-us-west-2      create     
 +   ├─ aws:s3:BucketVersioning              versioning-us-west-2  create     
 +   └─ aws:s3:BucketLifecycleConfiguration  lifecycle-us-west-2   create     

Outputs:
    bucket_arns : {
        us-east-1: [unknown]
        us-west-2: [unknown]
    }
    bucket_names: [
        [0]: [unknown]
        [1]: [unknown]
    ]

Resources:
    + 9 to create

Updating (dev):
     Type                                    Name                  Status              
 +   pulumi:pulumi:Stack                     iac-dev               created (90s)       
 +   ├─ pulumi:providers:aws                 provider-us-east-1    created (0.43s)     
 +   ├─ aws:cloudformation:Stack             bucket-us-east-1      created (18s)       
 +   ├─ pulumi:providers:aws                 provider-us-west-2    created (0.63s)     
 +   ├─ aws:cloudformation:Stack             bucket-us-west-2      created (19s)       
 +   ├─ aws:s3:BucketVersioning              versioning-us-east-1  created (2s)        
 +   ├─ aws:s3:BucketLifecycleConfiguration  lifecycle-us-east-1   created (58s)       
 +   ├─ aws:s3:BucketVersioning              versioning-us-west-2  created (3s)        
 +   └─ aws:s3:BucketLifecycleConfiguration  lifecycle-us-west-2   created (59s)       

Outputs:
    bucket_arns : {
        us-east-1: "arn:aws:s3:::bucket-us-east-1-084c512-bucket-cjui0p5hwhvb"
        us-west-2: "arn:aws:s3:::bucket-us-west-2-23d6990-bucket-8gy72xrbdxha"
    }
    bucket_names: [
        [0]: "bucket-us-east-1-084c512-bucket-cjui0p5hwhvb"
        [1]: "bucket-us-west-2-23d6990-bucket-8gy72xrbdxha"
    ]

Resources:
    + 9 created

Duration: 1m32s
```

### Zadanie 4 - wersja, która nie działa
```bash
(iac) marcin@marcin-ThinkPad-L14-Gen-1:~/Documents/MLOps/lab10$ pulumi preview
Previewing update (dev):
     Type                                       Name                        Plan       
 +   pulumi:pulumi:Stack                        iac-dev                     create     
 +   ├─ lab:index:RegionalBucket                lab-us-east-1               create     
 +   │  ├─ pulumi:providers:aws                 lab-us-east-1-provider      create     
 +   │  ├─ aws:s3:Bucket                        mlops-lab-us-east-1-bucket  create     
 +   │  ├─ aws:s3:BucketVersioning              lab-us-east-1-versioning    create     
 +   │  └─ aws:s3:BucketLifecycleConfiguration  lab-us-east-1-lifecycle     create     
 +   ├─ lab:index:RegionalBucket                lab-us-west-2               create     
 +   │  ├─ pulumi:providers:aws                 lab-us-west-2-provider      create     
 +   │  ├─ aws:s3:Bucket                        mlops-lab-us-west-2-bucket  create     
 +   │  ├─ aws:s3:BucketVersioning              lab-us-west-2-versioning    create     
 +   │  └─ aws:s3:BucketLifecycleConfiguration  lab-us-west-2-lifecycle     create     
 +   └─ lab:index:RegionalBucket                lab-eu-west-1               create     
 +      ├─ pulumi:providers:aws                 lab-eu-west-1-provider      create     
 +      ├─ aws:s3:Bucket                        mlops-lab-eu-west-1-bucket  create     
 +      ├─ aws:s3:BucketVersioning              lab-eu-west-1-versioning    create     
 +      └─ aws:s3:BucketLifecycleConfiguration  lab-eu-west-1-lifecycle     create     

Outputs:
    bucket_arns : {
        eu-west-1: [unknown]
        us-east-1: [unknown]
        us-west-2: [unknown]
    }
    bucket_names: [
        [0]: [unknown]
        [1]: [unknown]
        [2]: [unknown]
    ]

Resources:
    + 16 to create
```

### Zadanie 4 - wersja, która działa
```bash
(iac) marcin@marcin-ThinkPad-L14-Gen-1:~/Documents/MLOps/lab10$ pulumi preview
Previewing update (dev):
     Type                                       Name                        Plan       
 +   pulumi:pulumi:Stack                        iac-dev                     create     
 +   ├─ lab:index:RegionalBucket                lab-us-east-1               create     
 +   │  ├─ pulumi:providers:aws                 lab-us-east-1-provider      create     
 +   │  ├─ aws:cloudformation:Stack             mlops-lab-us-east-1-bucket  create     
 +   │  ├─ aws:s3:BucketVersioning              lab-us-east-1-versioning    create     
 +   │  └─ aws:s3:BucketLifecycleConfiguration  lab-us-east-1-lifecycle     create     
 +   └─ lab:index:RegionalBucket                lab-us-west-2               create     
 +      ├─ pulumi:providers:aws                 lab-us-west-2-provider      create     
 +      ├─ aws:cloudformation:Stack             mlops-lab-us-west-2-bucket  create     
 +      ├─ aws:s3:BucketLifecycleConfiguration  lab-us-west-2-lifecycle     create     
 +      └─ aws:s3:BucketVersioning              lab-us-west-2-versioning    create     

Outputs:
    bucket_arns : {
        us-east-1: [unknown]
        us-west-2: [unknown]
    }
    bucket_names: [
        [0]: [unknown]
        [1]: [unknown]
    ]

Resources:
    + 11 to create

(iac) marcin@marcin-ThinkPad-L14-Gen-1:~/Documents/MLOps/lab10$ pulumi up --yes
Previewing update (dev):
     Type                                       Name                        Plan       
 +   pulumi:pulumi:Stack                        iac-dev                     create     
 +   ├─ lab:index:RegionalBucket                lab-us-east-1               create     
 +   │  ├─ pulumi:providers:aws                 lab-us-east-1-provider      create     
 +   │  ├─ aws:cloudformation:Stack             mlops-lab-us-east-1-bucket  create     
 +   │  ├─ aws:s3:BucketVersioning              lab-us-east-1-versioning    create     
 +   │  └─ aws:s3:BucketLifecycleConfiguration  lab-us-east-1-lifecycle     create     
 +   └─ lab:index:RegionalBucket                lab-us-west-2               create     
 +      ├─ pulumi:providers:aws                 lab-us-west-2-provider      create     
 +      ├─ aws:cloudformation:Stack             mlops-lab-us-west-2-bucket  create     
 +      ├─ aws:s3:BucketVersioning              lab-us-west-2-versioning    create     
 +      └─ aws:s3:BucketLifecycleConfiguration  lab-us-west-2-lifecycle     create     

Outputs:
    bucket_arns : {
        us-east-1: [unknown]
        us-west-2: [unknown]
    }
    bucket_names: [
        [0]: [unknown]
        [1]: [unknown]
    ]

Resources:
    + 11 to create

Updating (dev):
     Type                                       Name                        Status              
 +   pulumi:pulumi:Stack                        iac-dev                     created (96s)       
 +   ├─ lab:index:RegionalBucket                lab-us-west-2               created (31s)       
 +   │  ├─ pulumi:providers:aws                 lab-us-west-2-provider      created (0.59s)     
 +   │  ├─ aws:cloudformation:Stack             mlops-lab-us-west-2-bucket  created (20s)       
 +   │  ├─ aws:s3:BucketVersioning              lab-us-west-2-versioning    created (2s)        
 +   │  └─ aws:s3:BucketLifecycleConfiguration  lab-us-west-2-lifecycle     created (59s)       
 +   └─ lab:index:RegionalBucket                lab-us-east-1               created (38s)       
 +      ├─ pulumi:providers:aws                 lab-us-east-1-provider      created (0.45s)     
 +      ├─ aws:cloudformation:Stack             mlops-lab-us-east-1-bucket  created (27s)       
 +      ├─ aws:s3:BucketVersioning              lab-us-east-1-versioning    created (2s)        
 +      └─ aws:s3:BucketLifecycleConfiguration  lab-us-east-1-lifecycle     created (58s)       

Outputs:
    bucket_arns : {
        us-east-1: "arn:aws:s3:::mlops-lab-us-east-1-bucket-e1b1301-bucket-uolmrbwutm4q"
        us-west-2: "arn:aws:s3:::mlops-lab-us-west-2-bucket-23eeac8-bucket-dsm6h2dosqwi"
    }
    bucket_names: [
        [0]: "mlops-lab-us-east-1-bucket-e1b1301-bucket-uolmrbwutm4q"
        [1]: "mlops-lab-us-west-2-bucket-23eeac8-bucket-dsm6h2dosqwi"
    ]

Resources:
    + 11 created

Duration: 1m38s
```

### Zadanie 5
```bash
(iac) marcin@marcin-ThinkPad-L14-Gen-1:~/Documents/MLOps/lab10$ pulumi preview
Previewing update (dev):
     Type                    Name          Plan       
 +   pulumi:pulumi:Stack     iac-dev       create     
 +   └─ aws:lambda:Function  lab-function  create     

Outputs:
    function_arn : [unknown]
    function_name: "lab-function-aeefe6a"

Resources:
    + 2 to create

(iac) marcin@marcin-ThinkPad-L14-Gen-1:~/Documents/MLOps/lab10$ pulumi up
Previewing update (dev):
     Type                    Name          Plan       
 +   pulumi:pulumi:Stack     iac-dev       create     
 +   └─ aws:lambda:Function  lab-function  create     

Outputs:
    function_arn : [unknown]
    function_name: "lab-function-318adf3"

Resources:
    + 2 to create

Do you want to perform this update? yes
Updating (dev):
     Type                    Name          Status           
 +   pulumi:pulumi:Stack     iac-dev       created (8s)     
 +   └─ aws:lambda:Function  lab-function  created (7s)     

Outputs:
    function_arn : "arn:aws:lambda:us-east-1:270092015653:function:lab-function-d109ec0"
    function_name: "lab-function-d109ec0"

Resources:
    + 2 created

Duration: 15s

(iac) marcin@marcin-ThinkPad-L14-Gen-1:~/Documents/MLOps/lab10$ aws lambda invoke \
    --function-name $(pulumi stack output function_name) \
    --payload '{}' \
    response.json && cat response.json
{
    "StatusCode": 200,
    "ExecutedVersion": "$LATEST"
}
{"statusCode": 200, "body": "{\"message\": \"Hello from Pulumi Lambda!\"}"}
```

### Zadanie 5 - bonus
```bash
(iac) marcin@marcin-ThinkPad-L14-Gen-1:~/Documents/MLOps/lab10$ pulumi preview
Previewing update (dev):
     Type                    Name          Plan       Info
     pulumi:pulumi:Stack     iac-dev                  
 ~   └─ aws:lambda:Function  lab-function  update     [diff: +environment~code,lastModified]

Resources:
    ~ 1 to update
    1 unchanged

(iac) marcin@marcin-ThinkPad-L14-Gen-1:~/Documents/MLOps/lab10$ pulumi up --yes
Previewing update (dev):
     Type                    Name          Plan       Info
     pulumi:pulumi:Stack     iac-dev                  
 ~   └─ aws:lambda:Function  lab-function  update     [diff: +environment~code,lastModified]

Resources:
    ~ 1 to update
    1 unchanged

Updating (dev):
     Type                    Name          Status            Info
     pulumi:pulumi:Stack     iac-dev                         
 ~   └─ aws:lambda:Function  lab-function  updated (13s)     [diff: +environment~code,lastModified]

Outputs:
    function_arn : "arn:aws:lambda:us-east-1:270092015653:function:lab-function-d109ec0"
    function_name: "lab-function-d109ec0"

Resources:
    ~ 1 updated
    1 unchanged

Duration: 21s

(iac) marcin@marcin-ThinkPad-L14-Gen-1:~/Documents/MLOps/lab10$ aws lambda invoke \
    --function-name $(pulumi stack output function_name) \
    --cli-binary-format raw-in-base64-out \
    --payload '{"name": "MLOps"}' \
    response.json && cat response.json
{
    "StatusCode": 200,
    "ExecutedVersion": "$LATEST"
}
{"statusCode": 200, "body": "{\"message\": \"Hello, MLOps!\"}"}

(iac) marcin@marcin-ThinkPad-L14-Gen-1:~/Documents/MLOps/lab10$ aws lambda invoke \
    --function-name $(pulumi stack output function_name) \
    --cli-binary-format raw-in-base64-out \
    --payload '{}' \
    response.json && cat response.json
{
    "StatusCode": 200,
    "ExecutedVersion": "$LATEST"
}
{"statusCode": 200, "body": "{\"message\": \"Hello, World!\"}"}

(iac) marcin@marcin-ThinkPad-L14-Gen-1:~/Documents/MLOps/lab10$ aws logs tail "/aws/lambda/$(pulumi stack output function_name)" --since 15m
2026-12-14T21:47:22.618000+00:00 2026/12/14/[$LATEST]ce3d9d27a705448a8db3b4b4b33bb5b0 INIT_START Runtime Version: python:3.11.mainlinev2.v86      Runtime Version ARN: arn:aws:lambda:us-east-1::runtime:aab4d64dfe6b39bd739cdb7fcb1566db6e57812d786b013d15a383b6aa64dd4d
2026-12-14T21:47:22.697000+00:00 2026/12/14/[$LATEST]ce3d9d27a705448a8db3b4b4b33bb5b0 START RequestId: 8b73dfbf-d6e4-40a6-a685-9a0d232f1710 Version: $LATEST
2026-12-14T21:47:22.698000+00:00 2026/12/14/[$LATEST]ce3d9d27a705448a8db3b4b4b33bb5b0 [INFO]    2026-12-14T21:47:22.698Z  8b73dfbf-d6e4-40a6-a685-9a0d232f1710    Invoked Lambda with name=MLOps (LOG_LEVEL=INFO)
2026-12-14T21:47:22.699000+00:00 2026/12/14/[$LATEST]ce3d9d27a705448a8db3b4b4b33bb5b0 END RequestId: 8b73dfbf-d6e4-40a6-a685-9a0d232f1710
2026-12-14T21:47:22.699000+00:00 2026/12/14/[$LATEST]ce3d9d27a705448a8db3b4b4b33bb5b0 REPORT RequestId: 8b73dfbf-d6e4-40a6-a685-9a0d232f1710      Duration: 1.79 ms       Billed Duration: 78 ms  Memory Size: 128 MB     Max Memory Used: 30 MB    Init Duration: 75.51 ms
2026-12-14T21:48:05.276000+00:00 2026/12/14/[$LATEST]ce3d9d27a705448a8db3b4b4b33bb5b0 START RequestId: ab4ee5be-4845-4b27-9ca5-474b333e0832 Version: $LATEST
2026-12-14T21:48:05.277000+00:00 2026/12/14/[$LATEST]ce3d9d27a705448a8db3b4b4b33bb5b0 [INFO]    2026-12-14T21:48:05.277Z  ab4ee5be-4845-4b27-9ca5-474b333e0832    Invoked Lambda with name=World (LOG_LEVEL=INFO)
2026-12-14T21:48:05.278000+00:00 2026/12/14/[$LATEST]ce3d9d27a705448a8db3b4b4b33bb5b0 END RequestId: ab4ee5be-4845-4b27-9ca5-474b333e0832
2026-12-14T21:48:05.278000+00:00 2026/12/14/[$LATEST]ce3d9d27a705448a8db3b4b4b33bb5b0 REPORT RequestId: ab4ee5be-4845-4b27-9ca5-474b333e0832      Duration: 1.39 ms       Billed Duration: 2 ms   Memory Size: 128 MB     Max Memory Used: 30 MB
```