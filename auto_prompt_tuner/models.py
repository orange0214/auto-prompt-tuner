from typing import Optional, List
from pydantic import BaseModel, Field
from datetime import datetime

class Article(BaseModel):
    """
    Represents an article extracted from the web.
    """
    url: str
    title: Optional[str] = None
    content: str
    source: Optional[str] = None
    extracted_at: datetime = Field(default_factory=datetime.utcnow)

class Summary(BaseModel):
    """
    Represents a generated summary for an article.
    """
    article_url: str
    summary_text: str
    prompt_version: str
    model_name: str
    generated_at: datetime = Field(default_factory=datetime.utcnow)

class Evaluation(BaseModel):
    """
    Represents an evaluation of a summary.
    """
    summary_id: Optional[str] = None # Could be a hash or DB ID
    score: float
    reasoning: str
    criteria: str
    evaluator_model: str
    evaluated_at: datetime = Field(default_factory=datetime.utcnow)

class Prompt(BaseModel):
    """
    Represents a version of the summarization prompt.
    """
    version: str
    template: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    parent_version: Optional[str] = None
    notes: Optional[str] = None
