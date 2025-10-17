provider "aws" {
    reagion = "us-east-2"
}
resource "aws_instance" "example" {
    ami           = "ami-07dc65f0259eca3a3"
    instance_type = "t2.micro"
}