# Day 12 – Introduction to n8n Workflow Automation

## 🎯 Objective

Today, I learned how to build my first automation workflow using n8n. I connected a public Wikipedia API with an AI language model to generate three simple StudyBuddy revision points.

## 🛠️ Workflow Built

**Manual Trigger → HTTP Request → Edit Fields → Basic LLM Chain**

### 1. Manual Trigger

A trigger starts a workflow. Manual Trigger allows me to start the workflow whenever I click the Execute Workflow button.

### 2. HTTP Request

The HTTP Request node communicates with an external API.

I used the Wikipedia REST API to retrieve an article about Artificial Intelligence. It returned information in JSON format.

### 3. Edit Fields

Edit Fields helps select, create, or modify the data passed to the next node.

I kept only two fields:

- `title`
- `extract`

### 4. Basic LLM Chain

The Basic LLM Chain sends the article content to an AI model using a prompt.

I connected my Groq/Gemini Chat Model and instructed it to generate exactly three easy-to-understand StudyBuddy revision points.

## 📚 Concepts Learned

### 1. Triggers

Triggers determine when a workflow starts. For example, Manual Trigger starts a workflow when a user executes it.

### 2. Nodes

Nodes are individual building blocks that perform specific tasks. Each node handles one part of the automation process.

### 3. JSON Items

JSON items are structured pieces of data passed between nodes. They contain information in key-value pairs.

Example:

```json
{
  "title": "Artificial intelligence",
  "extract": "AI enables machines to perform intelligent tasks."
}
```

### 4. Expressions

Expressions dynamically access and use data from previous nodes.

Examples:

- `{{ $json.title }}`
- `{{ $json.extract }}`

These expressions helped me pass the Wikipedia title and article content to the next node.

## ✅ Challenge Results

- Successfully started n8n locally.
- Created a four-node workflow.
- Retrieved Wikipedia information through an HTTP Request.
- Selected the required fields using Edit Fields.
- Connected an AI chat model to Basic LLM Chain.
- Generated three StudyBuddy revision points.
- Exported the workflow as a JSON file.

## 💡 What I Learned

I learned how visual workflow automation works and how different nodes communicate through JSON data. I also understood how expressions dynamically transfer information between nodes.

## 🚀 Next Step

Explore more n8n nodes and integrate workflow automation into my StudyBuddy project.