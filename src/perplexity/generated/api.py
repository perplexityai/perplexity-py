# ruff: noqa
# Generated from SDK OpenAPI. Do not edit.
from __future__ import annotations
from datetime import datetime
from functools import cached_property
import uuid as _uuid
from urllib.parse import quote
from pydantic import AwareDatetime, Field
from typing import Any, Mapping, Optional, Sequence, Union, cast, overload
from typing_extensions import Literal, TypeAlias
from typing_extensions import Never as Never
from .runtime import (
    AsyncAPIResource,
    AsyncBinaryAPIResponse,
    AsyncStream,
    BaseModel,
    BinaryAPIResponse,
    Body,
    FileInput,
    Headers,
    NoneType,
    NotGiven,
    Omit,
    Query,
    Stream,
    SyncAPIResource,
    Timeout,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
    make_request_options,
    not_given,
    omit,
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
)


def _path_segment(value: object) -> str:
    # Format through the base types so subclasses cannot change the text.
    if isinstance(value, str):
        text = str.__str__(value)
    elif isinstance(value, int) and not isinstance(value, bool):
        text = int.__repr__(value)
    elif isinstance(value, _uuid.UUID):
        text = _uuid.UUID.__str__(value)
    else:
        raise TypeError(
            f"Value of type {type(value).__name__} cannot be used as a path parameter"
        )
    if text in ("", ".", ".."):
        raise ValueError(f"Value {text!r} cannot be used as a path parameter")
    return quote(text, safe="")


def _without_omitted(values: Mapping[str, object]) -> dict[str, object]:
    return {key: value for key, value in values.items() if value is not omit}


def _without_omitted_headers(values: Mapping[str, object]) -> dict[str, str]:
    return {key: str(value) for key, value in values.items() if value is not omit}


AllowedToolCallersInput: TypeAlias = list[Literal["direct", "programmatic"]]
AllowedToolCallersOutput: TypeAlias = list[Literal["direct", "programmatic"]]


class AnnotationInput(BaseModel):
    end_index: Optional[int] = None
    start_index: Optional[int] = None
    title: Optional[str] = None
    type: Optional[str] = None
    url: Optional[str] = None


class AnnotationOutput(BaseModel):
    end_index: Optional[int] = None
    start_index: Optional[int] = None
    title: Optional[str] = None
    type: Optional[str] = None
    url: Optional[str] = None


class ApiChatCompletionsRequestInput(BaseModel):
    _debug_pro_search: Optional[bool] = None
    _force_new_agent: Union[bool, None] = None
    _inputs: Union[list[int], None] = None
    _prompt_token_length: Union[int, None] = None
    best_of: Union[int, None] = None
    country: Union[str, None] = None
    cum_logprobs: Union[bool, None] = None
    disable_search: Union[bool, None] = None
    diverse_first_token: Union[bool, None] = None
    enable_search_classifier: Union[bool, None] = None
    file_workspace_id: Union[str, None] = None
    frequency_penalty: Union[float, None] = None
    has_image_url: Optional[bool] = None
    image_domain_filter: Union[list[str], None] = None
    image_format_filter: Union[list[str], None] = None
    language_preference: Union[str, None] = None
    last_updated_after_filter: Union[str, None] = None
    last_updated_before_filter: Union[str, None] = None
    latitude: Union[float, None] = None
    logprobs: Union[bool, None] = None
    longitude: Union[float, None] = None
    max_tokens: Union[int, None] = None
    messages: list["ChatMessageInputInput"]
    model: str
    n: Union[int, None] = None
    num_images: Optional[int] = None
    num_search_results: Optional[int] = None
    parallel_tool_calls: Union[bool, None] = None
    presence_penalty: Union[float, None] = None
    ranking_model: Union[str, None] = None
    reasoning_effort: Union[Literal["minimal", "low", "medium", "high"], None] = None
    response_format: Union[
        "ResponseFormatTextInput",
        "ResponseFormatJSONSchemaInput",
        "ResponseFormatRegexInput",
        None,
    ] = None
    response_formatting_locale: Union[str, None] = None
    response_metadata: Union[dict[str, Any], None] = None
    return_images: Union[bool, None] = None
    return_related_questions: Union[bool, None] = None
    safe_search: Union[bool, None] = None
    search_after_date_filter: Union[str, None] = None
    search_before_date_filter: Union[str, None] = None
    search_domain_filter: Union[list[str], None] = None
    search_internal_properties: Union[dict[str, Any], None] = None
    search_language_filter: Union[list[str], None] = None
    search_mode: Union[Literal["web", "academic", "sec"], None] = None
    search_recency_filter: Union[
        Literal["hour", "day", "week", "month", "year"], None
    ] = None
    search_tenant: Union[str, None] = None
    stop: Union[str, list[str], None] = None
    stream: Union[bool, None] = None
    stream_mode: Optional[Literal["full", "concise"]] = None
    temperature: Union[float, None] = None
    thread_id: Union[str, None] = None
    tool_choice: Union[Literal["none", "auto", "required"], None] = None
    tools: Union[list["ToolSpecInput"], None] = None
    top_k: Union[int, None] = None
    top_logprobs: Union[int, None] = None
    top_p: Union[float, None] = None
    updated_after_timestamp: Union[int, None] = None
    updated_before_timestamp: Union[int, None] = None
    use_threads: Union[bool, None] = None
    user_original_query: Union[str, None] = None
    web_search_options: Optional["WebSearchOptionsInput"] = None


class ApiChatCompletionsRequestOutput(BaseModel):
    _debug_pro_search: Optional[bool] = None
    _force_new_agent: Union[bool, None] = None
    _inputs: Union[list[int], None] = None
    _prompt_token_length: Union[int, None] = None
    best_of: Union[int, None] = None
    country: Union[str, None] = None
    cum_logprobs: Union[bool, None] = None
    disable_search: Union[bool, None] = None
    diverse_first_token: Union[bool, None] = None
    enable_search_classifier: Union[bool, None] = None
    file_workspace_id: Union[str, None] = None
    frequency_penalty: Union[float, None] = None
    has_image_url: Optional[bool] = None
    image_domain_filter: Union[list[str], None] = None
    image_format_filter: Union[list[str], None] = None
    language_preference: Union[str, None] = None
    last_updated_after_filter: Union[str, None] = None
    last_updated_before_filter: Union[str, None] = None
    latitude: Union[float, None] = None
    logprobs: Union[bool, None] = None
    longitude: Union[float, None] = None
    max_tokens: Union[int, None] = None
    messages: list["ChatMessageInputOutput"]
    model: str
    n: Union[int, None] = None
    num_images: Optional[int] = None
    num_search_results: Optional[int] = None
    parallel_tool_calls: Union[bool, None] = None
    presence_penalty: Union[float, None] = None
    ranking_model: Union[str, None] = None
    reasoning_effort: Union[Literal["minimal", "low", "medium", "high"], None] = None
    response_format: Union[
        "ResponseFormatTextOutput",
        "ResponseFormatJSONSchemaOutput",
        "ResponseFormatRegexOutput",
        None,
    ] = None
    response_formatting_locale: Union[str, None] = None
    response_metadata: Union[dict[str, Any], None] = None
    return_images: Union[bool, None] = None
    return_related_questions: Union[bool, None] = None
    safe_search: Union[bool, None] = None
    search_after_date_filter: Union[str, None] = None
    search_before_date_filter: Union[str, None] = None
    search_domain_filter: Union[list[str], None] = None
    search_internal_properties: Union[dict[str, Any], None] = None
    search_language_filter: Union[list[str], None] = None
    search_mode: Union[Literal["web", "academic", "sec"], None] = None
    search_recency_filter: Union[
        Literal["hour", "day", "week", "month", "year"], None
    ] = None
    search_tenant: Union[str, None] = None
    stop: Union[str, list[str], None] = None
    stream: Union[bool, None] = None
    stream_mode: Optional[Literal["full", "concise"]] = None
    temperature: Union[float, None] = None
    thread_id: Union[str, None] = None
    tool_choice: Union[Literal["none", "auto", "required"], None] = None
    tools: Union[list["ToolSpecOutput"], None] = None
    top_k: Union[int, None] = None
    top_logprobs: Union[int, None] = None
    top_p: Union[float, None] = None
    updated_after_timestamp: Union[int, None] = None
    updated_before_timestamp: Union[int, None] = None
    use_threads: Union[bool, None] = None
    user_original_query: Union[str, None] = None
    web_search_options: Optional["WebSearchOptionsOutput"] = None


class ApiPublicSearchResultInput(BaseModel):
    date: Union[str, None] = None
    last_updated: Union[str, None] = None
    snippet: Optional[str] = None
    source: Optional[Literal["web", "attachment"]] = None
    title: str
    url: str


class ApiPublicSearchResultOutput(BaseModel):
    date: Union[str, None] = None
    last_updated: Union[str, None] = None
    snippet: Optional[str] = None
    source: Optional[Literal["web", "attachment"]] = None
    title: str
    url: str


class ApiSearchPageInput(BaseModel):
    date: Union[str, None] = None
    last_updated: Union[str, None] = None
    snippet: str
    title: str
    url: str


class ApiSearchPageOutput(BaseModel):
    date: Union[str, None] = None
    last_updated: Union[str, None] = None
    snippet: str
    title: str
    url: str


class ApiSearchRequestInput(BaseModel):
    country: Union[str, None] = None
    display_server_time: Optional[bool] = None
    last_updated_after_filter: Union[str, None] = None
    last_updated_before_filter: Union[str, None] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    max_results: Optional[int] = None
    max_tokens: Optional[int] = None
    max_tokens_per_page: Optional[int] = None
    query: Union[str, list[str]]
    search_after_date_filter: Union[str, None] = None
    search_before_date_filter: Union[str, None] = None
    search_context_size: Optional[Literal["low", "medium", "high", "full"]] = None
    search_domain_filter: Union[list[str], None] = None
    search_language_filter: Union[list[str], None] = None
    search_mode: Union[Literal["web", "academic", "sec"], None] = None
    search_recency_filter: Union[
        Literal["hour", "day", "week", "month", "year"], None
    ] = None
    search_type: Union[Literal["web", "fast", "people"], None] = None
    snapshot_as_of: Optional[AwareDatetime] = None


class ApiSearchRequestOutput(BaseModel):
    country: Union[str, None] = None
    display_server_time: Optional[bool] = None
    last_updated_after_filter: Union[str, None] = None
    last_updated_before_filter: Union[str, None] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    max_results: Optional[int] = None
    max_tokens: Optional[int] = None
    max_tokens_per_page: Optional[int] = None
    query: Union[str, list[str]]
    search_after_date_filter: Union[str, None] = None
    search_before_date_filter: Union[str, None] = None
    search_context_size: Optional[Literal["low", "medium", "high", "full"]] = None
    search_domain_filter: Union[list[str], None] = None
    search_language_filter: Union[list[str], None] = None
    search_mode: Union[Literal["web", "academic", "sec"], None] = None
    search_recency_filter: Union[
        Literal["hour", "day", "week", "month", "year"], None
    ] = None
    search_type: Union[Literal["web", "fast", "people"], None] = None
    snapshot_as_of: Optional[str] = None


class ApiSearchResponseInput(BaseModel):
    id: str
    results: list["ApiSearchPageInput"]
    server_time: Union[str, None] = None


class ApiSearchResponseOutput(BaseModel):
    id: str
    results: list["ApiSearchPageOutput"]
    server_time: Union[str, None] = None


class ApprovalFilterInput(BaseModel):
    read_only: Optional[bool] = None
    tool_names: Optional[list[str]] = None


class ApprovalFilterOutput(BaseModel):
    read_only: Optional[bool] = None
    tool_names: Optional[list[str]] = None


class ApprovalFiltersInput(BaseModel):
    always: Optional["ApprovalFilterInput"] = None
    never: Optional["ApprovalFilterInput"] = None


class ApprovalFiltersOutput(BaseModel):
    always: Optional["ApprovalFilterOutput"] = None
    never: Optional["ApprovalFilterOutput"] = None


class AsyncApiChatCompletionsRequestInput(BaseModel):
    idempotency_key: Union[str, None] = None
    request: "ApiChatCompletionsRequestInput"


class AsyncApiChatCompletionsRequestOutput(BaseModel):
    idempotency_key: Union[str, None] = None
    request: "ApiChatCompletionsRequestOutput"


class AsyncApiChatCompletionsResponseInput(BaseModel):
    completed_at: Union[int, None] = None
    created_at: int
    error_message: Union[str, None] = None
    failed_at: Union[int, None] = None
    id: str
    model: str
    response: Union["CompletionResponseInput", None] = None
    started_at: Union[int, None] = None
    status: "AsyncProcessingStatusInput"


class AsyncApiChatCompletionsResponseOutput(BaseModel):
    completed_at: Union[int, None] = None
    created_at: int
    error_message: Union[str, None] = None
    failed_at: Union[int, None] = None
    id: str
    model: str
    response: Union["CompletionResponseOutput", None] = None
    started_at: Union[int, None] = None
    status: "AsyncProcessingStatusOutput"


class AsyncApiChatCompletionsResponseSummaryInput(BaseModel):
    completed_at: Union[int, None] = None
    created_at: int
    failed_at: Union[int, None] = None
    id: str
    model: str
    started_at: Union[int, None] = None
    status: "AsyncProcessingStatusInput"


class AsyncApiChatCompletionsResponseSummaryOutput(BaseModel):
    completed_at: Union[int, None] = None
    created_at: int
    failed_at: Union[int, None] = None
    id: str
    model: str
    started_at: Union[int, None] = None
    status: "AsyncProcessingStatusOutput"


AsyncProcessingStatusInput: TypeAlias = Literal[
    "CREATED", "IN_PROGRESS", "COMPLETED", "FAILED"
]
AsyncProcessingStatusOutput: TypeAlias = Literal[
    "CREATED", "IN_PROGRESS", "COMPLETED", "FAILED"
]


class BatchInput(BaseModel):
    cancelled_at: Union[int, None] = None
    cancelling_at: Union[int, None] = None
    completed_at: Union[int, None] = None
    completion_window: str
    created_at: int
    endpoint: str
    error_file_id: Union[str, None] = None
    errors: Union["BatchErrorsInput", None] = None
    expired_at: Union[int, None] = None
    expires_at: Union[int, None] = None
    failed_at: Union[int, None] = None
    finalizing_at: Union[int, None] = None
    id: str
    in_progress_at: Union[int, None] = None
    input_file_id: str
    metadata: Union[dict[str, str], None] = None
    object: Literal["batch"]
    output_file_id: Union[str, None] = None
    request_counts: "BatchRequestCountsInput"
    status: Literal[
        "validating",
        "in_progress",
        "finalizing",
        "completed",
        "expired",
        "cancelling",
        "cancelled",
        "failed",
    ]
    usage: "BatchUsageInput"


class BatchOutput(BaseModel):
    cancelled_at: Union[int, None] = None
    cancelling_at: Union[int, None] = None
    completed_at: Union[int, None] = None
    completion_window: str
    created_at: int
    endpoint: str
    error_file_id: Union[str, None] = None
    errors: Union["BatchErrorsOutput", None] = None
    expired_at: Union[int, None] = None
    expires_at: Union[int, None] = None
    failed_at: Union[int, None] = None
    finalizing_at: Union[int, None] = None
    id: str
    in_progress_at: Union[int, None] = None
    input_file_id: str
    metadata: Union[dict[str, str], None] = None
    object: Literal["batch"]
    output_file_id: Union[str, None] = None
    request_counts: "BatchRequestCountsOutput"
    status: Literal[
        "validating",
        "in_progress",
        "finalizing",
        "completed",
        "expired",
        "cancelling",
        "cancelled",
        "failed",
    ]
    usage: "BatchUsageOutput"


class BatchCreateRequestInput(BaseModel):
    completion_window: Optional[Literal["24h"]] = None
    endpoint: Literal["/v1/responses"]
    input_file_id: str
    metadata: Union[dict[str, str], None] = None


class BatchCreateRequestOutput(BaseModel):
    completion_window: Optional[Literal["24h"]] = None
    endpoint: Literal["/v1/responses"]
    input_file_id: str
    metadata: Union[dict[str, str], None] = None


class BatchErrorInput(BaseModel):
    code: str
    line: Union[int, None] = None
    message: str


class BatchErrorOutput(BaseModel):
    code: str
    line: Union[int, None] = None
    message: str


class BatchErrorsInput(BaseModel):
    data: list["BatchErrorInput"]
    object: Literal["list"]


class BatchErrorsOutput(BaseModel):
    data: list["BatchErrorOutput"]
    object: Literal["list"]


class BatchListInput(BaseModel):
    data: list["BatchInput"]
    first_id: Union[str, None] = None
    has_more: bool
    last_id: Union[str, None] = None
    object: Literal["list"]


class BatchListOutput(BaseModel):
    data: list["BatchOutput"]
    first_id: Union[str, None] = None
    has_more: bool
    last_id: Union[str, None] = None
    object: Literal["list"]


class BatchRequestCountsInput(BaseModel):
    completed: int
    failed: int
    total: int


class BatchRequestCountsOutput(BaseModel):
    completed: int
    failed: int
    total: int


class BatchUsageInput(BaseModel):
    input_tokens: int
    input_tokens_details: "BatchUsageInputTokensDetailsInput"
    output_tokens: int
    output_tokens_details: "BatchUsageOutputTokensDetailsInput"
    total_tokens: int


class BatchUsageOutput(BaseModel):
    input_tokens: int
    input_tokens_details: "BatchUsageInputTokensDetailsOutput"
    output_tokens: int
    output_tokens_details: "BatchUsageOutputTokensDetailsOutput"
    total_tokens: int


class BatchUsageInputTokensDetailsInput(BaseModel):
    cached_tokens: int


class BatchUsageInputTokensDetailsOutput(BaseModel):
    cached_tokens: int


class BatchUsageOutputTokensDetailsInput(BaseModel):
    reasoning_tokens: int


class BatchUsageOutputTokensDetailsOutput(BaseModel):
    reasoning_tokens: int


class BrowserSessionResponseInput(BaseModel):
    session_id: Optional[str] = None
    status: Optional[Literal["running", "stopped"]] = None


class BrowserSessionResponseOutput(BaseModel):
    session_id: Optional[str] = None
    status: Optional[Literal["running", "stopped"]] = None


class BrowserToolInput(BaseModel):
    allowed_callers: Optional["AllowedToolCallersInput"] = None
    type: Literal["browser"]


class BrowserToolOutput(BaseModel):
    allowed_callers: Optional["AllowedToolCallersOutput"] = None
    type: Literal["browser"]


class BuiltinSkillInput(BaseModel):
    name: Literal[
        "search", "office", "office/docx", "office/pdf", "office/pptx", "office/xlsx"
    ]
    type: Literal["builtin"]


class BuiltinSkillOutput(BaseModel):
    name: Literal[
        "search", "office", "office/docx", "office/pdf", "office/pptx", "office/xlsx"
    ]
    type: Literal["builtin"]


class ChatMessageInputInput(BaseModel):
    content: Union[
        str,
        list[
            Union[
                "ChatMessageContentTextChunkInput",
                "ChatMessageContentImageChunkInput",
                "ChatMessageContentFileChunkInput",
                "ChatMessageContentPDFChunkInput",
                "ChatMessageContentVideoChunkInput",
            ]
        ],
        None,
    ]
    reasoning_steps: Union[list["ReasoningStepInputInput"], None] = None
    role: "ChatMessageRoleInput"
    tool_call_id: Union[str, None] = None
    tool_calls: Union[list["ToolCallInput"], None] = None


class ChatMessageInputOutput(BaseModel):
    content: Union[
        str,
        list[
            Union[
                "ChatMessageContentTextChunkOutput",
                "ChatMessageContentImageChunkOutput",
                "ChatMessageContentFileChunkOutput",
                "ChatMessageContentPDFChunkOutput",
                "ChatMessageContentVideoChunkOutput",
            ]
        ],
        None,
    ] = None
    reasoning_steps: Union[list["ReasoningStepInputOutput"], None] = None
    role: "ChatMessageRoleOutput"
    tool_call_id: Union[str, None] = None
    tool_calls: Union[list["ToolCallOutput"], None] = None


class ChatMessageOutputInput(BaseModel):
    content: Union[
        str,
        list[
            Union[
                "ChatMessageContentTextChunkInput",
                "ChatMessageContentImageChunkInput",
                "ChatMessageContentFileChunkInput",
                "ChatMessageContentPDFChunkInput",
                "ChatMessageContentVideoChunkInput",
            ]
        ],
        None,
    ]
    reasoning_steps: Union[list["ReasoningStepOutputInput"], None] = None
    role: "ChatMessageRoleInput"
    tool_call_id: Union[str, None] = None
    tool_calls: Union[list["ToolCallInput"], None] = None


class ChatMessageOutputOutput(BaseModel):
    content: Union[
        str,
        list[
            Union[
                "ChatMessageContentTextChunkOutput",
                "ChatMessageContentImageChunkOutput",
                "ChatMessageContentFileChunkOutput",
                "ChatMessageContentPDFChunkOutput",
                "ChatMessageContentVideoChunkOutput",
            ]
        ],
        None,
    ] = None
    reasoning_steps: Union[list["ReasoningStepOutputOutput"], None] = None
    role: "ChatMessageRoleOutput"
    tool_call_id: Union[str, None] = None
    tool_calls: Union[list["ToolCallOutput"], None] = None


class ChatMessageContentFileChunkInput(BaseModel):
    file_name: Union[str, None] = None
    file_url: Union["URLInput", str]
    type: Literal["file_url"]


class ChatMessageContentFileChunkOutput(BaseModel):
    file_name: Union[str, None] = None
    file_url: Union["URLOutput", str]
    type: Literal["file_url"]


class ChatMessageContentImageChunkInput(BaseModel):
    image_url: Union["URLInput", str]
    type: Literal["image_url"]


class ChatMessageContentImageChunkOutput(BaseModel):
    image_url: Union["URLOutput", str]
    type: Literal["image_url"]


class ChatMessageContentPDFChunkInput(BaseModel):
    pdf_url: Union["URLInput", str]
    type: Literal["pdf_url"]


class ChatMessageContentPDFChunkOutput(BaseModel):
    pdf_url: Union["URLOutput", str]
    type: Literal["pdf_url"]


class ChatMessageContentTextChunkInput(BaseModel):
    text: str
    type: Literal["text"]


class ChatMessageContentTextChunkOutput(BaseModel):
    text: str
    type: Literal["text"]


class ChatMessageContentVideoChunkInput(BaseModel):
    type: Literal["video_url"]
    video_url: Union["VideoURLInput", str]


class ChatMessageContentVideoChunkOutput(BaseModel):
    type: Literal["video_url"]
    video_url: Union["VideoURLOutput", str]


ChatMessageRoleInput: TypeAlias = Literal["system", "user", "assistant", "tool"]
ChatMessageRoleOutput: TypeAlias = Literal["system", "user", "assistant", "tool"]


class ChoiceInput(BaseModel):
    delta: "ChatMessageOutputInput"
    finish_reason: Union[Literal["stop", "length"], None] = None
    index: int
    message: "ChatMessageOutputInput"


class ChoiceOutput(BaseModel):
    delta: "ChatMessageOutputOutput"
    finish_reason: Union[Literal["stop", "length"], None] = None
    index: int
    message: "ChatMessageOutputOutput"


class CompletionResponseInput(BaseModel):
    choices: list["ChoiceInput"]
    citations: Union[list[str], None] = None
    created: int
    id: str
    model: str
    object: Optional[str] = None
    search_results: Union[list["ApiPublicSearchResultInput"], None] = None
    status: Union["CompletionResponseStatusInput", None] = None
    type: Union["CompletionResponseTypeInput", None] = None
    usage: Union["UsageInfoInput", None] = None


class CompletionResponseOutput(BaseModel):
    choices: list["ChoiceOutput"]
    citations: Union[list[str], None] = None
    created: int
    id: str
    model: str
    object: Optional[str] = None
    search_results: Union[list["ApiPublicSearchResultOutput"], None] = None
    status: Union["CompletionResponseStatusOutput", None] = None
    type: Union["CompletionResponseTypeOutput", None] = None
    usage: Union["UsageInfoOutput", None] = None


CompletionResponseStatusInput: TypeAlias = Literal["PENDING", "COMPLETED"]
CompletionResponseStatusOutput: TypeAlias = Literal["PENDING", "COMPLETED"]
CompletionResponseTypeInput: TypeAlias = Literal["message", "info", "end_of_stream"]
CompletionResponseTypeOutput: TypeAlias = Literal["message", "info", "end_of_stream"]


class ConnectorToolInput(BaseModel):
    allowed_callers: Optional["AllowedToolCallersInput"] = None
    allowed_tools: Optional[list[str]] = None
    id: str
    require_approval: Optional["RequireApprovalInput"] = None
    server_description: Optional[str] = None
    server_label: str
    type: Literal["connector"]


class ConnectorToolOutput(BaseModel):
    allowed_callers: Optional["AllowedToolCallersOutput"] = None
    allowed_tools: Optional[list[str]] = None
    id: str
    require_approval: Optional["RequireApprovalOutput"] = None
    server_description: Optional[str] = None
    server_label: str
    type: Literal["connector"]


class ContentPartInput(BaseModel):
    annotations: Optional[list["AnnotationInput"]] = None
    text: str
    type: "ContentPartTypeInput"


class ContentPartOutput(BaseModel):
    annotations: Optional[list["AnnotationOutput"]] = None
    text: str
    type: "ContentPartTypeOutput"


ContentPartTypeInput: TypeAlias = Literal["output_text"]
ContentPartTypeOutput: TypeAlias = Literal["output_text"]


class ContextCostInput(BaseModel):
    currency: "ContextCurrencyInput"
    total_cost: float


class ContextCostOutput(BaseModel):
    currency: "ContextCurrencyOutput"
    total_cost: float


ContextCurrencyInput: TypeAlias = Literal["USD"]
ContextCurrencyOutput: TypeAlias = Literal["USD"]


class ContextDocumentInput(BaseModel):
    highlights: Optional[str] = None
    html: Optional[str] = None
    links: Optional[list[str]] = None
    markdown: Optional[str] = None
    metadata: Optional["ContextMetadataInput"] = None
    status: "ContextStatusInput"
    url: str


class ContextDocumentOutput(BaseModel):
    highlights: Optional[str] = None
    html: Optional[str] = None
    links: Optional[list[str]] = None
    markdown: Optional[str] = None
    metadata: Optional["ContextMetadataOutput"] = None
    status: "ContextStatusOutput"
    url: str


class ContextHighlightsInput(BaseModel):
    max_tokens_per_url: Optional[int] = None
    query: str
    subqueries: Optional[list[str]] = None


class ContextHighlightsOutput(BaseModel):
    max_tokens_per_url: Optional[int] = None
    query: str
    subqueries: Optional[list[str]] = None


class ContextMarkdownOptionsInput(BaseModel):
    inline_links: Optional[bool] = None


class ContextMarkdownOptionsOutput(BaseModel):
    inline_links: Optional[bool] = None


class ContextMetadataInput(BaseModel):
    author: Optional[str] = None
    content_type: Optional[str] = None
    description: Optional[str] = None
    fetched_at: Optional[AwareDatetime] = None
    language: Optional[str] = None
    last_modified: Optional[str] = None
    origin: Optional[Literal["cached", "live"]] = None
    published_date: Optional[str] = None
    source_url: str
    title: Optional[str] = None


class ContextMetadataOutput(BaseModel):
    author: Optional[str] = None
    content_type: Optional[str] = None
    description: Optional[str] = None
    fetched_at: Optional[str] = None
    language: Optional[str] = None
    last_modified: Optional[str] = None
    origin: Optional[Literal["cached", "live"]] = None
    published_date: Optional[str] = None
    source_url: str
    title: Optional[str] = None


class ContextRequestInput(BaseModel):
    cache_only: Optional[bool] = None
    formats: Optional[list[Literal["markdown", "html", "links", "highlights"]]] = None
    highlights: Optional["ContextHighlightsInput"] = None
    if_modified_since: Optional[str] = None
    markdown: Optional["ContextMarkdownOptionsInput"] = None
    max_age_seconds: Optional[int] = None
    snapshot_as_of: Optional[AwareDatetime] = None
    timeout_ms: Optional[int] = None
    urls: list[str]


class ContextRequestOutput(BaseModel):
    cache_only: Optional[bool] = None
    formats: Optional[list[Literal["markdown", "html", "links", "highlights"]]] = None
    highlights: Optional["ContextHighlightsOutput"] = None
    if_modified_since: Optional[str] = None
    markdown: Optional["ContextMarkdownOptionsOutput"] = None
    max_age_seconds: Optional[int] = None
    snapshot_as_of: Optional[str] = None
    timeout_ms: Optional[int] = None
    urls: list[str]


class ContextResponseInput(BaseModel):
    request_id: str
    results: list["ContextDocumentInput"]
    usage: "ContextUsageInput"


class ContextResponseOutput(BaseModel):
    request_id: str
    results: list["ContextDocumentOutput"]
    usage: "ContextUsageOutput"


class ContextStatusInput(BaseModel):
    message: Optional[str] = None
    status_code: Optional[int] = None
    type: Literal[
        "ok",
        "not_modified",
        "invalid_url",
        "blocked",
        "bot_challenge",
        "crawl_failed",
        "crawl_timeout",
        "no_text",
        "no_content",
        "transient_error",
        "persistent_error",
        "internal_error",
    ]


class ContextStatusOutput(BaseModel):
    message: Optional[str] = None
    status_code: Optional[int] = None
    type: Literal[
        "ok",
        "not_modified",
        "invalid_url",
        "blocked",
        "bot_challenge",
        "crawl_failed",
        "crawl_timeout",
        "no_text",
        "no_content",
        "transient_error",
        "persistent_error",
        "internal_error",
    ]


class ContextUsageInput(BaseModel):
    cost: "ContextCostInput"
    fetched_urls: int


class ContextUsageOutput(BaseModel):
    cost: "ContextCostOutput"
    fetched_urls: int


class ContextualizedEmbeddingObjectInput(BaseModel):
    data: Optional[list["EmbeddingObjectInput"]] = None
    index: Optional[int] = None
    object: Optional[str] = None


class ContextualizedEmbeddingObjectOutput(BaseModel):
    data: Optional[list["EmbeddingObjectOutput"]] = None
    index: Optional[int] = None
    object: Optional[str] = None


class ContextualizedEmbeddingsRequestInput(BaseModel):
    dimensions: Optional[int] = None
    encoding_format: Optional[Literal["base64_int8", "base64_binary"]] = None
    input: list[list[str]]
    model: Literal["pplx-embed-context-v1-0.6b", "pplx-embed-context-v1-4b"]


class ContextualizedEmbeddingsRequestOutput(BaseModel):
    dimensions: Optional[int] = None
    encoding_format: Optional[Literal["base64_int8", "base64_binary"]] = None
    input: list[list[str]]
    model: Literal["pplx-embed-context-v1-0.6b", "pplx-embed-context-v1-4b"]


class ContextualizedEmbeddingsResponseInput(BaseModel):
    data: Optional[list["ContextualizedEmbeddingObjectInput"]] = None
    model: Optional[str] = None
    object: Optional[str] = None
    usage: Optional["EmbeddingsUsageInput"] = None


class ContextualizedEmbeddingsResponseOutput(BaseModel):
    data: Optional[list["ContextualizedEmbeddingObjectOutput"]] = None
    model: Optional[str] = None
    object: Optional[str] = None
    usage: Optional["EmbeddingsUsageOutput"] = None


class CostInput(BaseModel):
    citation_tokens_cost: Union[float, None] = None
    input_tokens_cost: float
    output_tokens_cost: float
    reasoning_tokens_cost: Union[float, None] = None
    request_cost: Union[float, None] = None
    search_queries_cost: Union[float, None] = None
    total_cost: float


class CostOutput(BaseModel):
    citation_tokens_cost: Union[float, None] = None
    input_tokens_cost: float
    output_tokens_cost: float
    reasoning_tokens_cost: Union[float, None] = None
    request_cost: Union[float, None] = None
    search_queries_cost: Union[float, None] = None
    total_cost: float


class CreateBrowserSessionRequestInput(BaseModel):
    pass


class CreateBrowserSessionRequestOutput(BaseModel):
    pass


class CreateMonitorRequestInput(BaseModel):
    allow_backfill: Optional[bool] = None
    goal: Optional[str] = None
    metadata: Optional["MonitorMetadataInput"] = None
    name: str
    schedule: "MonitorScheduleRequestInput"
    targets: "MonitorTargetsInput"
    webhook: Union["MonitorWebhookRequestInput", None] = None


class CreateMonitorRequestOutput(BaseModel):
    allow_backfill: Optional[bool] = None
    goal: Optional[str] = None
    metadata: Optional["MonitorMetadataOutput"] = None
    name: str
    schedule: "MonitorScheduleRequestOutput"
    targets: "MonitorTargetsOutput"
    webhook: Union["MonitorWebhookRequestOutput", None] = None


CurrencyInput: TypeAlias = Literal["USD"]
CurrencyOutput: TypeAlias = Literal["USD"]


class CustomSkillInput(BaseModel):
    id: str
    type: Literal["custom"]
    version: Optional[str] = None


class CustomSkillOutput(BaseModel):
    id: str
    type: Literal["custom"]
    version: Optional[str] = None


DateInput: TypeAlias = str
DateOutput: TypeAlias = str


class DateFiltersInput(BaseModel):
    last_updated_after_filter: Optional["DateInput"] = None
    last_updated_before_filter: Optional["DateInput"] = None
    search_after_date_filter: Optional["DateInput"] = None
    search_before_date_filter: Optional["DateInput"] = None
    search_recency_filter: Optional["SearchRecencyFilterInput"] = None


class DateFiltersOutput(BaseModel):
    last_updated_after_filter: Optional["DateOutput"] = None
    last_updated_before_filter: Optional["DateOutput"] = None
    search_after_date_filter: Optional["DateOutput"] = None
    search_before_date_filter: Optional["DateOutput"] = None
    search_recency_filter: Optional["SearchRecencyFilterOutput"] = None


DecisionAnswerInput: TypeAlias = Union[
    "DecisionNoulAnswerInput", "DecisionScoreAnswerInput", "DecisionChoiceAnswerInput"
]
DecisionAnswerOutput: TypeAlias = Union[
    "DecisionNoulAnswerOutput",
    "DecisionScoreAnswerOutput",
    "DecisionChoiceAnswerOutput",
]


class DecisionChoiceAnswerInput(BaseModel):
    choice: str
    confidence: float
    probabilities: dict[str, float]
    type: Literal["choice"]


class DecisionChoiceAnswerOutput(BaseModel):
    choice: str
    confidence: float
    probabilities: dict[str, float]
    type: Literal["choice"]


class DecisionChoiceQuestionInput(BaseModel):
    criteria: dict[str, Union[str, dict[str, Any], list[Any], None]]
    instructions: Union[str, dict[str, Any], list[Any], None] = None
    type: Literal["choice"]


class DecisionChoiceQuestionOutput(BaseModel):
    criteria: dict[str, Union[str, dict[str, Any], list[Any], None]]
    instructions: Union[str, dict[str, Any], list[Any], None] = None
    type: Literal["choice"]


class DecisionFetchedResultInput(BaseModel):
    snippet: str
    title: str
    url: str


class DecisionFetchedResultOutput(BaseModel):
    snippet: str
    title: str
    url: str


class DecisionNoulAnswerInput(BaseModel):
    noul: float
    type: Literal["noul"]


class DecisionNoulAnswerOutput(BaseModel):
    noul: float
    type: Literal["noul"]


class DecisionNoulCriteriaInput(BaseModel):
    false: Union[str, dict[str, Any], list[Any], None] = None
    true: Union[str, dict[str, Any], list[Any], None] = None


class DecisionNoulCriteriaOutput(BaseModel):
    false: Union[str, dict[str, Any], list[Any], None] = None
    true: Union[str, dict[str, Any], list[Any], None] = None


class DecisionNoulQuestionInput(BaseModel):
    criteria: Optional["DecisionNoulCriteriaInput"] = None
    instructions: Union[str, dict[str, Any], list[Any], None] = None
    type: Literal["noul"]


class DecisionNoulQuestionOutput(BaseModel):
    criteria: Optional["DecisionNoulCriteriaOutput"] = None
    instructions: Union[str, dict[str, Any], list[Any], None] = None
    type: Literal["noul"]


DecisionQuestionInput: TypeAlias = Union[
    "DecisionNoulQuestionInput",
    "DecisionChoiceQuestionInput",
    "DecisionScoreQuestionInput",
]
DecisionQuestionOutput: TypeAlias = Union[
    "DecisionNoulQuestionOutput",
    "DecisionChoiceQuestionOutput",
    "DecisionScoreQuestionOutput",
]


class DecisionScoreAnswerInput(BaseModel):
    confidence: float
    legend: dict[str, Union[str, dict[str, Any], list[Any]]]
    probabilities: dict[str, float]
    score: float
    type: Literal["score"]


class DecisionScoreAnswerOutput(BaseModel):
    confidence: float
    legend: dict[str, Union[str, dict[str, Any], list[Any]]]
    probabilities: dict[str, float]
    score: float
    type: Literal["score"]


class DecisionScoreQuestionInput(BaseModel):
    criteria: list[Union[str, dict[str, Any], list[Any]]]
    instructions: Union[str, dict[str, Any], list[Any], None] = None
    type: Literal["score"]


class DecisionScoreQuestionOutput(BaseModel):
    criteria: list[Union[str, dict[str, Any], list[Any]]]
    instructions: Union[str, dict[str, Any], list[Any], None] = None
    type: Literal["score"]


class DecisionSearchResultInput(BaseModel):
    date: Optional[str] = None
    last_updated: Optional[str] = None
    snippet: str
    title: str
    url: str


class DecisionSearchResultOutput(BaseModel):
    date: Optional[str] = None
    last_updated: Optional[str] = None
    snippet: str
    title: str
    url: str


class DecisionToolCallDetailsInput(BaseModel):
    invocation: int


class DecisionToolCallDetailsOutput(BaseModel):
    invocation: int


class DecisionUsageInput(BaseModel):
    input_tokens: int
    output_tokens: int
    tool_calls_details: Optional[dict[str, "DecisionToolCallDetailsInput"]] = None


class DecisionUsageOutput(BaseModel):
    input_tokens: int
    output_tokens: int
    tool_calls_details: Optional[dict[str, "DecisionToolCallDetailsOutput"]] = None


class DecisionsRequestInput(BaseModel):
    max_staleness: Optional[int] = None
    mode: Optional[Literal["web_grounding"]] = None
    model: str
    questions: dict[str, "DecisionQuestionInput"]
    state: Union[str, dict[str, Any], list[Any]]


class DecisionsRequestOutput(BaseModel):
    max_staleness: Optional[int] = None
    mode: Optional[Literal["web_grounding"]] = None
    model: str
    questions: dict[str, "DecisionQuestionOutput"]
    state: Union[str, dict[str, Any], list[Any]]


class DecisionsResponseInput(BaseModel):
    answers: dict[str, "DecisionAnswerInput"]
    fetched_results: Optional[list["DecisionFetchedResultInput"]] = None
    model: str
    search_results: Optional[list["DecisionSearchResultInput"]] = None
    usage: "DecisionUsageInput"


class DecisionsResponseOutput(BaseModel):
    answers: dict[str, "DecisionAnswerOutput"]
    fetched_results: Optional[list["DecisionFetchedResultOutput"]] = None
    model: str
    search_results: Optional[list["DecisionSearchResultOutput"]] = None
    usage: "DecisionUsageOutput"


class DeleteMonitorResponseInput(BaseModel):
    deleted: bool
    id: str
    object: Literal["monitor"]


class DeleteMonitorResponseOutput(BaseModel):
    deleted: bool
    id: str
    object: Literal["monitor"]


class EmbeddingObjectInput(BaseModel):
    data: Optional[list["EmbeddingObjectInput"]] = None
    embedding: Optional[str] = None
    index: Optional[int] = None
    object: Optional[str] = None


class EmbeddingObjectOutput(BaseModel):
    data: Optional[list["EmbeddingObjectOutput"]] = None
    embedding: Optional[str] = None
    index: Optional[int] = None
    object: Optional[str] = None


class EmbeddingsRequestInput(BaseModel):
    dimensions: Optional[int] = None
    encoding_format: Optional[Literal["base64_int8", "base64_binary"]] = None
    input: Union[
        str, list[str], list[list[str]], list["EmbeddingsRequestInputVariant4ItemInput"]
    ]
    input_type: Optional[Literal["query", "document"]] = None
    model: Literal[
        "pplx-embed-v1-0.6b",
        "pplx-embed-v1-4b",
        "pplx-embed-v2-context-9b",
        "pplx-embed-v2-context-0.6b",
    ]
    num_chunks: Optional[Literal[1, 2, 4, 8, 16, 32]] = None


class EmbeddingsRequestOutput(BaseModel):
    dimensions: Optional[int] = None
    encoding_format: Optional[Literal["base64_int8", "base64_binary"]] = None
    input: Union[
        str,
        list[str],
        list[list[str]],
        list["EmbeddingsRequestInputVariant4ItemOutput"],
    ]
    input_type: Optional[Literal["query", "document"]] = None
    model: Literal[
        "pplx-embed-v1-0.6b",
        "pplx-embed-v1-4b",
        "pplx-embed-v2-context-9b",
        "pplx-embed-v2-context-0.6b",
    ]
    num_chunks: Optional[Literal[1, 2, 4, 8, 16, 32]] = None


class EmbeddingsRequestInputVariant4ItemInput(BaseModel):
    image: str
    type: Literal["image"]


class EmbeddingsRequestInputVariant4ItemOutput(BaseModel):
    image: str
    type: Literal["image"]


class EmbeddingsResponseInput(BaseModel):
    data: Optional[list["EmbeddingObjectInput"]] = None
    model: Optional[str] = None
    object: Optional[str] = None
    usage: Optional["EmbeddingsUsageInput"] = None


class EmbeddingsResponseOutput(BaseModel):
    data: Optional[list["EmbeddingObjectOutput"]] = None
    model: Optional[str] = None
    object: Optional[str] = None
    usage: Optional["EmbeddingsUsageOutput"] = None


class EmbeddingsUsageInput(BaseModel):
    cost: Optional["EmbeddingsUsageCostInput"] = None
    prompt_tokens: Optional[int] = None
    total_tokens: Optional[int] = None


class EmbeddingsUsageOutput(BaseModel):
    cost: Optional["EmbeddingsUsageCostOutput"] = None
    prompt_tokens: Optional[int] = None
    total_tokens: Optional[int] = None


class EmbeddingsUsageCostInput(BaseModel):
    currency: Optional[Literal["USD"]] = None
    input_cost: Optional[float] = None
    total_cost: Optional[float] = None


class EmbeddingsUsageCostOutput(BaseModel):
    currency: Optional[Literal["USD"]] = None
    input_cost: Optional[float] = None
    total_cost: Optional[float] = None


class ErrorInfoInput(BaseModel):
    code: Optional[str] = None
    message: str
    type: Optional[str] = None


class ErrorInfoOutput(BaseModel):
    code: Optional[str] = None
    message: str
    type: Optional[str] = None


class EventMonitorInput(BaseModel):
    id: str
    metadata: dict[str, str]
    name: str
    pause_reason: Optional["MonitorPauseReasonInput"] = None
    status: "MonitorStatusInput"


class EventMonitorOutput(BaseModel):
    id: str
    metadata: dict[str, str]
    name: str
    pause_reason: Optional["MonitorPauseReasonOutput"] = None
    status: "MonitorStatusOutput"


EventTypeInput: TypeAlias = Literal[
    "response.created",
    "response.in_progress",
    "response.completed",
    "response.failed",
    "response.output_item.added",
    "response.output_item.done",
    "response.output_text.delta",
    "response.output_text.done",
    "response.reasoning.started",
    "response.reasoning.search_queries",
    "response.reasoning.search_results",
    "response.reasoning.image_search_queries",
    "response.reasoning.image_search_results",
    "response.reasoning.fetch_url_queries",
    "response.reasoning.fetch_url_results",
    "response.reasoning.stopped",
    "response.skill.loaded",
    "response.sandbox.created",
    "response.sandbox.results",
]
EventTypeOutput: TypeAlias = Literal[
    "response.created",
    "response.in_progress",
    "response.completed",
    "response.failed",
    "response.output_item.added",
    "response.output_item.done",
    "response.output_text.delta",
    "response.output_text.done",
    "response.reasoning.started",
    "response.reasoning.search_queries",
    "response.reasoning.search_results",
    "response.reasoning.image_search_queries",
    "response.reasoning.image_search_results",
    "response.reasoning.fetch_url_queries",
    "response.reasoning.fetch_url_results",
    "response.reasoning.stopped",
    "response.skill.loaded",
    "response.sandbox.created",
    "response.sandbox.results",
]


class ExecutePythonStepDetailsInput(BaseModel):
    code: str
    result: str


class ExecutePythonStepDetailsOutput(BaseModel):
    code: str
    result: str


class FetchUrlContentStepDetailsInput(BaseModel):
    contents: list["ApiPublicSearchResultInput"]


class FetchUrlContentStepDetailsOutput(BaseModel):
    contents: list["ApiPublicSearchResultOutput"]


class FetchUrlQueriesEventInput(BaseModel):
    sequence_number: int
    thought: Optional[str] = None
    type: Literal["response.reasoning.fetch_url_queries"]
    urls: list[str]


class FetchUrlQueriesEventOutput(BaseModel):
    sequence_number: int
    thought: Optional[str] = None
    type: Literal["response.reasoning.fetch_url_queries"]
    urls: list[str]


class FetchUrlResultsEventInput(BaseModel):
    contents: list["UrlContentInput"]
    sequence_number: int
    thought: Optional[str] = None
    type: Literal["response.reasoning.fetch_url_results"]


class FetchUrlResultsEventOutput(BaseModel):
    contents: list["UrlContentOutput"]
    sequence_number: int
    thought: Optional[str] = None
    type: Literal["response.reasoning.fetch_url_results"]


class FetchUrlResultsOutputItemInput(BaseModel):
    contents: list["UrlContentInput"]
    type: Literal["fetch_url_results"]


class FetchUrlResultsOutputItemOutput(BaseModel):
    contents: list["UrlContentOutput"]
    type: Literal["fetch_url_results"]


class FetchUrlToolInput(BaseModel):
    allowed_callers: Optional["AllowedToolCallersInput"] = None
    filters: Optional["FetchUrlToolFiltersInput"] = None
    max_urls: Optional[int] = None
    type: Literal["fetch_url"]


class FetchUrlToolOutput(BaseModel):
    allowed_callers: Optional["AllowedToolCallersOutput"] = None
    filters: Optional["FetchUrlToolFiltersOutput"] = None
    max_urls: Optional[int] = None
    type: Literal["fetch_url"]


class FetchUrlToolFiltersInput(BaseModel):
    snapshot_as_of: Optional[AwareDatetime] = None


class FetchUrlToolFiltersOutput(BaseModel):
    snapshot_as_of: Optional[str] = None


class FileDeletedInput(BaseModel):
    deleted: bool
    id: str
    object: Literal["file"]


class FileDeletedOutput(BaseModel):
    deleted: bool
    id: str
    object: Literal["file"]


class FileObjectInput(BaseModel):
    bytes: int
    created_at: int
    expires_at: Union[int, None] = None
    filename: str
    id: str
    object: Literal["file"]
    purpose: "FilePurposeInput"


class FileObjectOutput(BaseModel):
    bytes: int
    created_at: int
    expires_at: Union[int, None] = None
    filename: str
    id: str
    object: Literal["file"]
    purpose: "FilePurposeOutput"


class FileObjectListInput(BaseModel):
    data: list["FileObjectInput"]
    first_id: Union[str, None] = None
    has_more: bool
    last_id: Union[str, None] = None
    object: Literal["list"]


class FileObjectListOutput(BaseModel):
    data: list["FileObjectOutput"]
    first_id: Union[str, None] = None
    has_more: bool
    last_id: Union[str, None] = None
    object: Literal["list"]


FilePurposeInput: TypeAlias = Literal["batch", "batch_output"]
FilePurposeOutput: TypeAlias = Literal["batch", "batch_output"]


class FileUploadInput(BaseModel):
    file: FileInput
    purpose: Literal["batch"]


class FileUploadOutput(BaseModel):
    file: str
    purpose: Literal["batch"]


class FinanceResultInput(BaseModel):
    category: str
    content: str
    sources: Optional[list[str]] = None
    tickers: Optional[list[str]] = None


class FinanceResultOutput(BaseModel):
    category: str
    content: str
    sources: Optional[list[str]] = None
    tickers: Optional[list[str]] = None


class FinanceResultsOutputItemInput(BaseModel):
    categories: Optional[list[str]] = None
    results: list["FinanceResultInput"]
    tickers: Optional[list[str]] = None
    type: Literal["finance_results"]


class FinanceResultsOutputItemOutput(BaseModel):
    categories: Optional[list[str]] = None
    results: list["FinanceResultOutput"]
    tickers: Optional[list[str]] = None
    type: Literal["finance_results"]


class FinanceSearchToolInput(BaseModel):
    allowed_callers: Optional["AllowedToolCallersInput"] = None
    type: Literal["finance_search"]


class FinanceSearchToolOutput(BaseModel):
    allowed_callers: Optional["AllowedToolCallersOutput"] = None
    type: Literal["finance_search"]


class FunctionCallInputInput(BaseModel):
    arguments: str
    call_id: str
    caller: Optional["ProgramToolCallerInput"] = None
    name: str
    thought_signature: Optional[str] = None
    type: Literal["function_call"]


class FunctionCallInputOutput(BaseModel):
    arguments: str
    call_id: str
    caller: Optional["ProgramToolCallerOutput"] = None
    name: str
    thought_signature: Optional[str] = None
    type: Literal["function_call"]


class FunctionCallOutputImagePartInput(BaseModel):
    detail: Optional[Literal["low", "high", "auto"]] = None
    image_url: str
    type: Literal["input_image"]


class FunctionCallOutputImagePartOutput(BaseModel):
    detail: Optional[Literal["low", "high", "auto"]] = None
    image_url: str
    type: Literal["input_image"]


class FunctionCallOutputInputInput(BaseModel):
    call_id: str
    caller: Optional["ProgramToolCallerInput"] = None
    id: Optional[str] = None
    name: Optional[str] = None
    output: Union[
        str,
        list[
            Union["FunctionCallOutputTextPartInput", "FunctionCallOutputImagePartInput"]
        ],
    ]
    status: Optional[Literal["in_progress", "completed", "incomplete"]] = None
    thought_signature: Optional[str] = None
    type: Literal["function_call_output"]


class FunctionCallOutputInputOutput(BaseModel):
    call_id: str
    caller: Optional["ProgramToolCallerOutput"] = None
    id: Optional[str] = None
    name: Optional[str] = None
    output: Union[
        str,
        list[
            Union[
                "FunctionCallOutputTextPartOutput", "FunctionCallOutputImagePartOutput"
            ]
        ],
    ]
    status: Optional[Literal["in_progress", "completed", "incomplete"]] = None
    thought_signature: Optional[str] = None
    type: Literal["function_call_output"]


class FunctionCallOutputItemInput(BaseModel):
    arguments: str
    call_id: str
    caller: Optional["ProgramToolCallerInput"] = None
    id: str
    name: str
    status: "StatusInput"
    thought_signature: Optional[str] = None
    type: Literal["function_call"]


class FunctionCallOutputItemOutput(BaseModel):
    arguments: str
    call_id: str
    caller: Optional["ProgramToolCallerOutput"] = None
    id: str
    name: str
    status: "StatusOutput"
    thought_signature: Optional[str] = None
    type: Literal["function_call"]


class FunctionCallOutputTextPartInput(BaseModel):
    text: str
    type: Literal["input_text"]


class FunctionCallOutputTextPartOutput(BaseModel):
    text: str
    type: Literal["input_text"]


class FunctionSpecInput(BaseModel):
    description: str
    name: str
    parameters: "ParameterSpecInput"
    strict: Union[bool, None] = None


class FunctionSpecOutput(BaseModel):
    description: str
    name: str
    parameters: "ParameterSpecOutput"
    strict: Union[bool, None] = None


class FunctionToolInput(BaseModel):
    allowed_callers: Optional["AllowedToolCallersInput"] = None
    description: Optional[str] = None
    name: str
    output_schema: Optional[dict[str, Any]] = None
    parameters: Optional[dict[str, Any]] = None
    strict: Optional[bool] = None
    type: Literal["function"]


class FunctionToolOutput(BaseModel):
    allowed_callers: Optional["AllowedToolCallersOutput"] = None
    description: Optional[str] = None
    name: str
    output_schema: Optional[dict[str, Any]] = None
    parameters: Optional[dict[str, Any]] = None
    strict: Optional[bool] = None
    type: Literal["function"]


class HTTPValidationErrorInput(BaseModel):
    detail: Optional[list["ValidationErrorInput"]] = None


class HTTPValidationErrorOutput(BaseModel):
    detail: Optional[list["ValidationErrorOutput"]] = None


class ImageResultInput(BaseModel):
    height: int
    image_url: str
    origin_url: str
    title: Optional[str] = None
    width: int


class ImageResultOutput(BaseModel):
    height: int
    image_url: str
    origin_url: str
    title: Optional[str] = None
    width: int


class ImageSearchFiltersInput(BaseModel):
    domain_filter: Optional[list[str]] = None
    format_filter: Optional[
        list[Literal["bmp", "gif", "jpeg", "png", "webp", "svg"]]
    ] = None
    safe_search: Optional[bool] = None


class ImageSearchFiltersOutput(BaseModel):
    domain_filter: Optional[list[str]] = None
    format_filter: Optional[
        list[Literal["bmp", "gif", "jpeg", "png", "webp", "svg"]]
    ] = None
    safe_search: Optional[bool] = None


class ImageSearchQueriesEventInput(BaseModel):
    call_id: str
    queries: list[str]
    sequence_number: int
    thought: Optional[str] = None
    type: Literal["response.reasoning.image_search_queries"]


class ImageSearchQueriesEventOutput(BaseModel):
    call_id: str
    queries: list[str]
    sequence_number: int
    thought: Optional[str] = None
    type: Literal["response.reasoning.image_search_queries"]


class ImageSearchResultsEventInput(BaseModel):
    call_id: str
    results: list["ImageResultInput"]
    sequence_number: int
    thought: Optional[str] = None
    type: Literal["response.reasoning.image_search_results"]
    usage: Optional["ResponsesUsageInput"] = None


class ImageSearchResultsEventOutput(BaseModel):
    call_id: str
    results: list["ImageResultOutput"]
    sequence_number: int
    thought: Optional[str] = None
    type: Literal["response.reasoning.image_search_results"]
    usage: Optional["ResponsesUsageOutput"] = None


class ImageSearchResultsOutputItemInput(BaseModel):
    error: Optional[str] = None
    queries: Optional[list[str]] = None
    results: list["ImageResultInput"]
    type: Literal["image_search_results"]


class ImageSearchResultsOutputItemOutput(BaseModel):
    error: Optional[str] = None
    queries: Optional[list[str]] = None
    results: list["ImageResultOutput"]
    type: Literal["image_search_results"]


class ImageSearchToolInput(BaseModel):
    allowed_callers: Optional["AllowedToolCallersInput"] = None
    filters: Optional["ImageSearchFiltersInput"] = None
    max_results: Optional[int] = None
    type: Literal["image_search"]


class ImageSearchToolOutput(BaseModel):
    allowed_callers: Optional["AllowedToolCallersOutput"] = None
    filters: Optional["ImageSearchFiltersOutput"] = None
    max_results: Optional[int] = None
    type: Literal["image_search"]


class InlineSkillInput(BaseModel):
    description: str
    instructions: str
    name: str
    type: Literal["inline"]


class InlineSkillOutput(BaseModel):
    description: str
    instructions: str
    name: str
    type: Literal["inline"]


InputInput: TypeAlias = Union[str, list["InputItemInput"]]
InputOutput: TypeAlias = Union[str, list["InputItemOutput"]]
InputContentInput: TypeAlias = Union[str, list["InputContentPartInput"]]
InputContentOutput: TypeAlias = Union[str, list["InputContentPartOutput"]]


class InputContentPartInput(BaseModel):
    file_data: Optional[str] = None
    file_url: Optional[str] = None
    filename: Optional[str] = None
    image_url: Optional[str] = None
    prompt_cache_breakpoint: Optional["PromptCacheBreakpointInput"] = None
    text: Optional[str] = None
    type: Literal["input_text", "input_image", "input_file"]


class InputContentPartOutput(BaseModel):
    file_data: Optional[str] = None
    file_url: Optional[str] = None
    filename: Optional[str] = None
    image_url: Optional[str] = None
    prompt_cache_breakpoint: Optional["PromptCacheBreakpointOutput"] = None
    text: Optional[str] = None
    type: Literal["input_text", "input_image", "input_file"]


InputItemInput: TypeAlias = Union[
    "ProgramOutputItemInput",
    "ProgramResultOutputItemInput",
    "InputMessageInput",
    "FunctionCallOutputInputInput",
    "FunctionCallInputInput",
    "ReasoningInputItemInput",
    "McpApprovalResponseInputInput",
    "McpApprovalRequestInputInput",
    "McpCallInputInput",
    "McpListToolsInputInput",
]
InputItemOutput: TypeAlias = Union[
    "ProgramOutputItemOutput",
    "ProgramResultOutputItemOutput",
    "InputMessageOutput",
    "FunctionCallOutputInputOutput",
    "FunctionCallInputOutput",
    "ReasoningInputItemOutput",
    "McpApprovalResponseInputOutput",
    "McpApprovalRequestInputOutput",
    "McpCallInputOutput",
    "McpListToolsInputOutput",
]


class InputMessageInput(BaseModel):
    content: "InputContentInput"
    role: Literal["user", "assistant", "system", "developer"]
    type: Optional[Literal["message"]] = None


class InputMessageOutput(BaseModel):
    content: "InputContentOutput"
    role: Literal["user", "assistant", "system", "developer"]
    type: Optional[Literal["message"]] = None


class InputTokensDetailsInput(BaseModel):
    cache_creation_input_tokens: Optional[int] = None
    cache_read_input_tokens: Optional[int] = None
    cached_tokens: int


class InputTokensDetailsOutput(BaseModel):
    cache_creation_input_tokens: Optional[int] = None
    cache_read_input_tokens: Optional[int] = None
    cached_tokens: int


class JSONSchemaInput(BaseModel):
    description: Union[str, None] = None
    name: Union[str, None] = None
    schema_: dict[str, Any] = Field(alias="schema")
    strict: Union[bool, None] = None


class JSONSchemaOutput(BaseModel):
    description: Union[str, None] = None
    name: Union[str, None] = None
    schema_: dict[str, Any] = Field(alias="schema")
    strict: Union[bool, None] = None


class JSONSchemaFormatInput(BaseModel):
    description: Optional[str] = None
    name: str
    schema_: dict[str, Any] = Field(alias="schema")
    strict: Optional[bool] = None


class JSONSchemaFormatOutput(BaseModel):
    description: Optional[str] = None
    name: str
    schema_: dict[str, Any] = Field(alias="schema")
    strict: Optional[bool] = None


class ListAsyncApiChatCompletionsResponseInput(BaseModel):
    next_token: Union[str, None] = None
    requests: list["AsyncApiChatCompletionsResponseSummaryInput"]


class ListAsyncApiChatCompletionsResponseOutput(BaseModel):
    next_token: Union[str, None] = None
    requests: list["AsyncApiChatCompletionsResponseSummaryOutput"]


class ManagedSkillInput(BaseModel):
    created_at: Optional[AwareDatetime] = None
    description: Optional[str] = None
    latest_revision: Optional[str] = None
    name: Optional[str] = None
    revision: Optional[str] = None
    skill_id: str
    updated_at: Optional[AwareDatetime] = None


class ManagedSkillOutput(BaseModel):
    created_at: Optional[str] = None
    description: Optional[str] = None
    latest_revision: Optional[str] = None
    name: Optional[str] = None
    revision: Optional[str] = None
    skill_id: str
    updated_at: Optional[str] = None


class McpApprovalRequestInputInput(BaseModel):
    arguments: str
    connector_id: Optional[str] = None
    id: str
    name: str
    server_label: str
    thought_signature: Optional[str] = None
    type: Literal["mcp_approval_request"]


class McpApprovalRequestInputOutput(BaseModel):
    arguments: str
    connector_id: Optional[str] = None
    id: str
    name: str
    server_label: str
    thought_signature: Optional[str] = None
    type: Literal["mcp_approval_request"]


class McpApprovalRequestOutputItemInput(BaseModel):
    arguments: str
    connector_id: Optional[str] = None
    id: str
    name: str
    server_label: str
    thought_signature: Optional[str] = None
    type: Literal["mcp_approval_request"]


class McpApprovalRequestOutputItemOutput(BaseModel):
    arguments: str
    connector_id: Optional[str] = None
    id: str
    name: str
    server_label: str
    thought_signature: Optional[str] = None
    type: Literal["mcp_approval_request"]


class McpApprovalResponseInputInput(BaseModel):
    approval_request_id: str
    approve: bool
    id: Optional[str] = None
    reason: Optional[str] = None
    type: Literal["mcp_approval_response"]


class McpApprovalResponseInputOutput(BaseModel):
    approval_request_id: str
    approve: bool
    id: Optional[str] = None
    reason: Optional[str] = None
    type: Literal["mcp_approval_response"]


class McpCallInputInput(BaseModel):
    approval_request_id: Optional[str] = None
    arguments: str
    connector_id: Optional[str] = None
    error: Optional[str] = None
    id: str
    name: str
    output: Optional[str] = None
    server_label: str
    type: Literal["mcp_call"]


class McpCallInputOutput(BaseModel):
    approval_request_id: Optional[str] = None
    arguments: str
    connector_id: Optional[str] = None
    error: Optional[str] = None
    id: str
    name: str
    output: Optional[str] = None
    server_label: str
    type: Literal["mcp_call"]


class McpCallOutputItemInput(BaseModel):
    approval_request_id: Optional[str] = None
    arguments: str
    connector_id: Optional[str] = None
    error: Union[str, None] = None
    id: str
    name: str
    output: Optional[str] = None
    server_label: str
    type: Literal["mcp_call"]


class McpCallOutputItemOutput(BaseModel):
    approval_request_id: Optional[str] = None
    arguments: str
    connector_id: Optional[str] = None
    error: Union[str, None] = None
    id: str
    name: str
    output: Optional[str] = None
    server_label: str
    type: Literal["mcp_call"]


class McpListToolsInputInput(BaseModel):
    error: Optional[str] = None
    id: Optional[str] = None
    server_label: Optional[str] = None
    tools: Optional[list["McpToolDefInput"]] = None
    type: Literal["mcp_list_tools"]


class McpListToolsInputOutput(BaseModel):
    error: Optional[str] = None
    id: Optional[str] = None
    server_label: Optional[str] = None
    tools: Optional[list["McpToolDefOutput"]] = None
    type: Literal["mcp_list_tools"]


class McpListToolsOutputItemInput(BaseModel):
    connector_id: Optional[str] = None
    error: Optional[str] = None
    id: str
    server_label: str
    tools: list["McpToolDefInput"]
    type: Literal["mcp_list_tools"]


class McpListToolsOutputItemOutput(BaseModel):
    connector_id: Optional[str] = None
    error: Optional[str] = None
    id: str
    server_label: str
    tools: list["McpToolDefOutput"]
    type: Literal["mcp_list_tools"]


class McpToolInput(BaseModel):
    allowed_callers: Optional["AllowedToolCallersInput"] = None
    allowed_tools: Optional[list[str]] = None
    authorization: Optional[str] = None
    defer_loading: Optional[bool] = None
    headers: Optional[dict[str, str]] = None
    require_approval: Optional["RequireApprovalInput"] = None
    server_label: str
    server_url: str
    type: Literal["mcp"]


class McpToolOutput(BaseModel):
    allowed_callers: Optional["AllowedToolCallersOutput"] = None
    allowed_tools: Optional[list[str]] = None
    authorization: Optional[str] = None
    defer_loading: Optional[bool] = None
    headers: Optional[dict[str, str]] = None
    require_approval: Optional["RequireApprovalOutput"] = None
    server_label: str
    server_url: str
    type: Literal["mcp"]


class McpToolDefInput(BaseModel):
    annotations: Optional["McpToolDefAnnotationsInput"] = None
    description: Optional[str] = None
    input_schema: dict[str, Any]
    name: str


class McpToolDefOutput(BaseModel):
    annotations: Optional["McpToolDefAnnotationsOutput"] = None
    description: Optional[str] = None
    input_schema: dict[str, Any]
    name: str


class McpToolDefAnnotationsInput(BaseModel):
    read_only: Optional[bool] = None


class McpToolDefAnnotationsOutput(BaseModel):
    read_only: Optional[bool] = None


class MessageOutputItemInput(BaseModel):
    content: list["ContentPartInput"]
    id: str
    role: "RoleTypeInput"
    status: "StatusInput"
    type: Literal["message"]


class MessageOutputItemOutput(BaseModel):
    content: list["ContentPartOutput"]
    id: str
    role: "RoleTypeOutput"
    status: "StatusOutput"
    type: Literal["message"]


class ModelInput(BaseModel):
    created: int
    id: str
    object: Literal["model"]
    owned_by: str
    pricing: Optional["ModelPricingInput"] = None


class ModelOutput(BaseModel):
    created: int
    id: str
    object: Literal["model"]
    owned_by: str
    pricing: Optional["ModelPricingOutput"] = None


class ModelListInput(BaseModel):
    data: list["ModelInput"]
    object: Literal["list"]


class ModelListOutput(BaseModel):
    data: list["ModelOutput"]
    object: Literal["list"]


class ModelPricingInput(BaseModel):
    cache_read: Optional[float] = None
    cache_write: Optional[float] = None
    input: float
    output: float
    unit: Literal["usd_per_1m_tokens"]


class ModelPricingOutput(BaseModel):
    cache_read: Optional[float] = None
    cache_write: Optional[float] = None
    input: float
    output: float
    unit: Literal["usd_per_1m_tokens"]


class MonitorInput(BaseModel):
    allow_backfill: Optional[bool] = None
    created_at: "MonitorTimestampInput"
    current_run_id: Optional[str] = None
    goal: str
    id: str
    last_run: Optional["MonitorLastRunInput"] = None
    metadata: "MonitorMetadataInput"
    name: str
    next_run_at: Optional["MonitorTimestampInput"] = None
    object: Literal["monitor"]
    pause_reason: Optional["MonitorPauseReasonInput"] = None
    schedule: "MonitorScheduleInput"
    status: "MonitorStatusInput"
    targets: list["MonitorTargetInput"]
    updated_at: "MonitorTimestampInput"
    webhook: Optional["MonitorWebhookInput"] = None


class MonitorOutput(BaseModel):
    allow_backfill: Optional[bool] = None
    created_at: "MonitorTimestampOutput"
    current_run_id: Optional[str] = None
    goal: str
    id: str
    last_run: Optional["MonitorLastRunOutput"] = None
    metadata: "MonitorMetadataOutput"
    name: str
    next_run_at: Optional["MonitorTimestampOutput"] = None
    object: Literal["monitor"]
    pause_reason: Optional["MonitorPauseReasonOutput"] = None
    schedule: "MonitorScheduleOutput"
    status: "MonitorStatusOutput"
    targets: list["MonitorTargetOutput"]
    updated_at: "MonitorTimestampOutput"
    webhook: Optional["MonitorWebhookOutput"] = None


class MonitorAgentFiltersInput(BaseModel):
    exclude_domains: list["MonitorDomainInput"]
    freshness: list["MonitorFreshnessInput"]
    include_domains: list["MonitorDomainInput"]


class MonitorAgentFiltersOutput(BaseModel):
    exclude_domains: list["MonitorDomainOutput"]
    freshness: list["MonitorFreshnessOutput"]
    include_domains: list["MonitorDomainOutput"]


class MonitorAgentFiltersRequestInput(BaseModel):
    exclude_domains: Optional[list[str]] = None
    freshness: Optional[list["MonitorFreshnessInput"]] = None
    include_domains: Optional[list[str]] = None


class MonitorAgentFiltersRequestOutput(BaseModel):
    exclude_domains: Optional[list[str]] = None
    freshness: Optional[list["MonitorFreshnessOutput"]] = None
    include_domains: Optional[list[str]] = None


class MonitorAgentProfileReferenceInput(BaseModel):
    id: str
    type: Literal["custom"]
    version: Optional[str] = None


class MonitorAgentProfileReferenceOutput(BaseModel):
    id: str
    type: Literal["custom"]
    version: Optional[str] = None


class MonitorAgentSourceInput(BaseModel):
    published_at: Optional["MonitorTimestampInput"] = None
    title: Optional[str] = None
    url: str


class MonitorAgentSourceOutput(BaseModel):
    published_at: Optional["MonitorTimestampOutput"] = None
    title: Optional[str] = None
    url: str


class MonitorAgentTargetInput(BaseModel):
    effort: Optional[str] = None
    filters: "MonitorAgentFiltersInput"
    input: str
    profile: Optional["MonitorAgentProfileReferenceInput"] = None
    type: Literal["agent"]


class MonitorAgentTargetOutput(BaseModel):
    effort: Optional[str] = None
    filters: "MonitorAgentFiltersOutput"
    input: str
    profile: Optional["MonitorAgentProfileReferenceOutput"] = None
    type: Literal["agent"]


class MonitorAgentTargetRequestInput(BaseModel):
    effort: Optional[str] = None
    filters: Optional["MonitorAgentFiltersRequestInput"] = None
    input: str
    profile: Optional["MonitorAgentProfileReferenceInput"] = None
    type: Literal["agent"]


class MonitorAgentTargetRequestOutput(BaseModel):
    effort: Optional[str] = None
    filters: Optional["MonitorAgentFiltersRequestOutput"] = None
    input: str
    profile: Optional["MonitorAgentProfileReferenceOutput"] = None
    type: Literal["agent"]


class MonitorAgentUpdateChangeInput(BaseModel):
    confidence: float
    id: "MonitorChangeIdInput"
    sources: list["MonitorAgentSourceInput"]
    text: str
    title: str
    type: Literal["agent_update"]
    url: Optional[str] = None


class MonitorAgentUpdateChangeOutput(BaseModel):
    confidence: float
    id: "MonitorChangeIdOutput"
    sources: list["MonitorAgentSourceOutput"]
    text: str
    title: str
    type: Literal["agent_update"]
    url: Optional[str] = None


MonitorChangeInput: TypeAlias = Union[
    "MonitorSearchResultChangeInput",
    "MonitorPageChangeInput",
    "MonitorAgentUpdateChangeInput",
]
MonitorChangeOutput: TypeAlias = Union[
    "MonitorSearchResultChangeOutput",
    "MonitorPageChangeOutput",
    "MonitorAgentUpdateChangeOutput",
]
MonitorChangeIdInput: TypeAlias = str
MonitorChangeIdOutput: TypeAlias = str


class MonitorChangesDetectedEventInput(BaseModel):
    data: "MonitorRunEventDataInput"
    id: "MonitorEventIdInput"
    object: "MonitorEventObjectInput"
    timestamp: "MonitorTimestampInput"
    type: Literal["monitor.changes.detected"]


class MonitorChangesDetectedEventOutput(BaseModel):
    data: "MonitorRunEventDataOutput"
    id: "MonitorEventIdOutput"
    object: "MonitorEventObjectOutput"
    timestamp: "MonitorTimestampOutput"
    type: Literal["monitor.changes.detected"]


class MonitorCreatedEventInput(BaseModel):
    data: "MonitorRunEventDataInput"
    id: "MonitorEventIdInput"
    object: "MonitorEventObjectInput"
    timestamp: "MonitorTimestampInput"
    type: Literal["monitor.created"]


class MonitorCreatedEventOutput(BaseModel):
    data: "MonitorRunEventDataOutput"
    id: "MonitorEventIdOutput"
    object: "MonitorEventObjectOutput"
    timestamp: "MonitorTimestampOutput"
    type: Literal["monitor.created"]


class MonitorCronScheduleInput(BaseModel):
    cron: str
    timezone: str
    type: Literal["cron"]


class MonitorCronScheduleOutput(BaseModel):
    cron: str
    timezone: str
    type: Literal["cron"]


class MonitorCronScheduleRequestInput(BaseModel):
    cron: str
    timezone: Optional[str] = None
    type: Literal["cron"]


class MonitorCronScheduleRequestOutput(BaseModel):
    cron: str
    timezone: Optional[str] = None
    type: Literal["cron"]


MonitorCurrencyInput: TypeAlias = Literal["USD"]
MonitorCurrencyOutput: TypeAlias = Literal["USD"]


class MonitorDiffInput(BaseModel):
    added_lines: int
    removed_lines: int
    truncated: bool
    unified: str


class MonitorDiffOutput(BaseModel):
    added_lines: int
    removed_lines: int
    truncated: bool
    unified: str


MonitorDomainInput: TypeAlias = str
MonitorDomainOutput: TypeAlias = str
MonitorEventInput: TypeAlias = Union[
    "MonitorChangesDetectedEventInput",
    "MonitorRunCompletedEventInput",
    "MonitorPausedEventInput",
    "MonitorCreatedEventInput",
    "MonitorWebhookTestEventInput",
]
MonitorEventOutput: TypeAlias = Union[
    "MonitorChangesDetectedEventOutput",
    "MonitorRunCompletedEventOutput",
    "MonitorPausedEventOutput",
    "MonitorCreatedEventOutput",
    "MonitorWebhookTestEventOutput",
]
MonitorEventIdInput: TypeAlias = str
MonitorEventIdOutput: TypeAlias = str
MonitorEventObjectInput: TypeAlias = Literal["event"]
MonitorEventObjectOutput: TypeAlias = Literal["event"]
MonitorEventTypeInput: TypeAlias = Literal[
    "monitor.changes.detected",
    "monitor.run.completed",
    "monitor.paused",
    "monitor.created",
]
MonitorEventTypeOutput: TypeAlias = Literal[
    "monitor.changes.detected",
    "monitor.run.completed",
    "monitor.paused",
    "monitor.created",
]
MonitorFreshnessInput: TypeAlias = Literal["published", "updated"]
MonitorFreshnessOutput: TypeAlias = Literal["published", "updated"]


class MonitorIntervalScheduleInput(BaseModel):
    interval: str
    type: Literal["interval"]


class MonitorIntervalScheduleOutput(BaseModel):
    interval: str
    type: Literal["interval"]


class MonitorIntervalScheduleRequestInput(BaseModel):
    interval: str
    type: Literal["interval"]


class MonitorIntervalScheduleRequestOutput(BaseModel):
    interval: str
    type: Literal["interval"]


class MonitorJudgeInput(BaseModel):
    threshold: Optional[float] = None


class MonitorJudgeOutput(BaseModel):
    threshold: Optional[float] = None


class MonitorJudgeRequestInput(BaseModel):
    threshold: Optional[float] = None


class MonitorJudgeRequestOutput(BaseModel):
    threshold: Optional[float] = None


class MonitorLastRunInput(BaseModel):
    change_count: int
    finished_at: "MonitorTimestampInput"
    id: str
    status: "MonitorRunStatusInput"


class MonitorLastRunOutput(BaseModel):
    change_count: int
    finished_at: "MonitorTimestampOutput"
    id: str
    status: "MonitorRunStatusOutput"


class MonitorListInput(BaseModel):
    data: list["MonitorInput"]
    has_more: bool
    object: Literal["list"]


class MonitorListOutput(BaseModel):
    data: list["MonitorOutput"]
    has_more: bool
    object: Literal["list"]


class MonitorMetadataInput(BaseModel):
    pass


class MonitorMetadataOutput(BaseModel):
    pass


class MonitorPageChangeInput(BaseModel):
    confidence: float
    diff: "MonitorDiffInput"
    fetched_at: "MonitorTimestampInput"
    id: "MonitorChangeIdInput"
    previous_fetched_at: "MonitorTimestampInput"
    title: Optional[str] = None
    type: Literal["page_change"]
    url: str


class MonitorPageChangeOutput(BaseModel):
    confidence: float
    diff: "MonitorDiffOutput"
    fetched_at: "MonitorTimestampOutput"
    id: "MonitorChangeIdOutput"
    previous_fetched_at: "MonitorTimestampOutput"
    title: Optional[str] = None
    type: Literal["page_change"]
    url: str


class MonitorPageTargetInput(BaseModel):
    judge: Optional["MonitorJudgeInput"] = None
    type: Literal["page"]
    url: str


class MonitorPageTargetOutput(BaseModel):
    judge: Optional["MonitorJudgeOutput"] = None
    type: Literal["page"]
    url: str


class MonitorPageTargetErrorInput(BaseModel):
    code: "MonitorTargetErrorCodeInput"
    message: str
    status_code: Optional[int] = None
    type: Literal["page"]
    url: str


class MonitorPageTargetErrorOutput(BaseModel):
    code: "MonitorTargetErrorCodeOutput"
    message: str
    status_code: Optional[int] = None
    type: Literal["page"]
    url: str


class MonitorPageTargetRequestInput(BaseModel):
    judge: Optional["MonitorJudgeRequestInput"] = None
    type: Literal["page"]
    url: str


class MonitorPageTargetRequestOutput(BaseModel):
    judge: Optional["MonitorJudgeRequestOutput"] = None
    type: Literal["page"]
    url: str


MonitorPauseReasonInput: TypeAlias = Literal[
    "user", "insufficient_credits", "org_policy", "webhook_failing", "source_failing"
]
MonitorPauseReasonOutput: TypeAlias = Literal[
    "user", "insufficient_credits", "org_policy", "webhook_failing", "source_failing"
]


class MonitorPausedEventInput(BaseModel):
    data: "MonitorPausedEventDataInput"
    id: "MonitorEventIdInput"
    object: "MonitorEventObjectInput"
    timestamp: "MonitorTimestampInput"
    type: Literal["monitor.paused"]


class MonitorPausedEventOutput(BaseModel):
    data: "MonitorPausedEventDataOutput"
    id: "MonitorEventIdOutput"
    object: "MonitorEventObjectOutput"
    timestamp: "MonitorTimestampOutput"
    type: Literal["monitor.paused"]


class MonitorPausedEventDataInput(BaseModel):
    monitor: "PausedEventMonitorInput"
    run: Optional["MonitorRunInput"] = None


class MonitorPausedEventDataOutput(BaseModel):
    monitor: "PausedEventMonitorOutput"
    run: Optional["MonitorRunOutput"] = None


class MonitorRunInput(BaseModel):
    changes: list["MonitorChangeInput"]
    counts: "MonitorRunCountsInput"
    created_at: "MonitorTimestampInput"
    error: Optional["MonitorRunErrorInput"] = None
    finished_at: Optional["MonitorTimestampInput"] = None
    id: str
    monitor_id: str
    object: Literal["monitor.run"]
    status: "MonitorRunStatusInput"
    target_errors: list["MonitorTargetErrorInput"]
    trigger: "MonitorRunTriggerInput"
    usage: "MonitorRunUsageInput"
    window: Optional["MonitorRunWindowInput"] = None


class MonitorRunOutput(BaseModel):
    changes: list["MonitorChangeOutput"]
    counts: "MonitorRunCountsOutput"
    created_at: "MonitorTimestampOutput"
    error: Optional["MonitorRunErrorOutput"] = None
    finished_at: Optional["MonitorTimestampOutput"] = None
    id: str
    monitor_id: str
    object: Literal["monitor.run"]
    status: "MonitorRunStatusOutput"
    target_errors: list["MonitorTargetErrorOutput"]
    trigger: "MonitorRunTriggerOutput"
    usage: "MonitorRunUsageOutput"
    window: Optional["MonitorRunWindowOutput"] = None


class MonitorRunCompletedEventInput(BaseModel):
    data: "MonitorRunEventDataInput"
    id: "MonitorEventIdInput"
    object: "MonitorEventObjectInput"
    timestamp: "MonitorTimestampInput"
    type: Literal["monitor.run.completed"]


class MonitorRunCompletedEventOutput(BaseModel):
    data: "MonitorRunEventDataOutput"
    id: "MonitorEventIdOutput"
    object: "MonitorEventObjectOutput"
    timestamp: "MonitorTimestampOutput"
    type: Literal["monitor.run.completed"]


class MonitorRunCostInput(BaseModel):
    currency: "MonitorCurrencyInput"
    total_cost: float


class MonitorRunCostOutput(BaseModel):
    currency: "MonitorCurrencyOutput"
    total_cost: float


class MonitorRunCountsInput(BaseModel):
    candidates: int
    changes: int
    errors: int


class MonitorRunCountsOutput(BaseModel):
    candidates: int
    changes: int
    errors: int


class MonitorRunErrorInput(BaseModel):
    code: Optional["MonitorRunFailureCodeInput"] = None
    message: str
    skip_reason: Optional["MonitorPauseReasonInput"] = None


class MonitorRunErrorOutput(BaseModel):
    code: Optional["MonitorRunFailureCodeOutput"] = None
    message: str
    skip_reason: Optional["MonitorPauseReasonOutput"] = None


class MonitorRunEventDataInput(BaseModel):
    monitor: "EventMonitorInput"
    run: "MonitorRunInput"


class MonitorRunEventDataOutput(BaseModel):
    monitor: "EventMonitorOutput"
    run: "MonitorRunOutput"


MonitorRunFailureCodeInput: TypeAlias = Literal[
    "gate_unavailable",
    "detect_failed",
    "judge_failed",
    "source_failed",
    "notify_failed",
    "timed_out",
]
MonitorRunFailureCodeOutput: TypeAlias = Literal[
    "gate_unavailable",
    "detect_failed",
    "judge_failed",
    "source_failed",
    "notify_failed",
    "timed_out",
]


class MonitorRunListInput(BaseModel):
    data: list["MonitorRunInput"]
    has_more: bool
    object: Literal["list"]


class MonitorRunListOutput(BaseModel):
    data: list["MonitorRunOutput"]
    has_more: bool
    object: Literal["list"]


MonitorRunStatusInput: TypeAlias = Literal[
    "queued", "running", "succeeded", "failed", "skipped"
]
MonitorRunStatusOutput: TypeAlias = Literal[
    "queued", "running", "succeeded", "failed", "skipped"
]
MonitorRunTriggerInput: TypeAlias = Literal["schedule", "manual"]
MonitorRunTriggerOutput: TypeAlias = Literal["schedule", "manual"]


class MonitorRunUsageInput(BaseModel):
    cost: "MonitorRunCostInput"
    fetched_urls: int


class MonitorRunUsageOutput(BaseModel):
    cost: "MonitorRunCostOutput"
    fetched_urls: int


class MonitorRunWindowInput(BaseModel):
    from_: "MonitorTimestampInput" = Field(alias="from")
    to: "MonitorTimestampInput"


class MonitorRunWindowOutput(BaseModel):
    from_: "MonitorTimestampOutput" = Field(alias="from")
    to: "MonitorTimestampOutput"


MonitorScheduleInput: TypeAlias = Union[
    "MonitorIntervalScheduleInput", "MonitorCronScheduleInput"
]
MonitorScheduleOutput: TypeAlias = Union[
    "MonitorIntervalScheduleOutput", "MonitorCronScheduleOutput"
]
MonitorScheduleRequestInput: TypeAlias = Union[
    "MonitorIntervalScheduleRequestInput", "MonitorCronScheduleRequestInput"
]
MonitorScheduleRequestOutput: TypeAlias = Union[
    "MonitorIntervalScheduleRequestOutput", "MonitorCronScheduleRequestOutput"
]


class MonitorSearchFiltersInput(BaseModel):
    exclude_domains: list["MonitorDomainInput"]
    freshness: list["MonitorFreshnessInput"]
    include_domains: list["MonitorDomainInput"]


class MonitorSearchFiltersOutput(BaseModel):
    exclude_domains: list["MonitorDomainOutput"]
    freshness: list["MonitorFreshnessOutput"]
    include_domains: list["MonitorDomainOutput"]


class MonitorSearchFiltersRequestInput(BaseModel):
    exclude_domains: Optional[list[str]] = None
    freshness: Optional[list["MonitorFreshnessInput"]] = None
    include_domains: Optional[list[str]] = None


class MonitorSearchFiltersRequestOutput(BaseModel):
    exclude_domains: Optional[list[str]] = None
    freshness: Optional[list["MonitorFreshnessOutput"]] = None
    include_domains: Optional[list[str]] = None


class MonitorSearchResultChangeInput(BaseModel):
    confidence: float
    id: "MonitorChangeIdInput"
    last_updated_at: Optional["MonitorTimestampInput"] = None
    published_at: Optional["MonitorTimestampInput"] = None
    snippet: Optional[str] = None
    title: Optional[str] = None
    type: Literal["search_result"]
    url: str


class MonitorSearchResultChangeOutput(BaseModel):
    confidence: float
    id: "MonitorChangeIdOutput"
    last_updated_at: Optional["MonitorTimestampOutput"] = None
    published_at: Optional["MonitorTimestampOutput"] = None
    snippet: Optional[str] = None
    title: Optional[str] = None
    type: Literal["search_result"]
    url: str


class MonitorSearchTargetInput(BaseModel):
    filters: "MonitorSearchFiltersInput"
    judge: Optional["MonitorJudgeInput"] = None
    max_results: int
    query: str
    type: Literal["search"]


class MonitorSearchTargetOutput(BaseModel):
    filters: "MonitorSearchFiltersOutput"
    judge: Optional["MonitorJudgeOutput"] = None
    max_results: int
    query: str
    type: Literal["search"]


class MonitorSearchTargetRequestInput(BaseModel):
    filters: Optional["MonitorSearchFiltersRequestInput"] = None
    judge: Optional["MonitorJudgeRequestInput"] = None
    max_results: Optional[int] = None
    query: str
    type: Literal["search"]


class MonitorSearchTargetRequestOutput(BaseModel):
    filters: Optional["MonitorSearchFiltersRequestOutput"] = None
    judge: Optional["MonitorJudgeRequestOutput"] = None
    max_results: Optional[int] = None
    query: str
    type: Literal["search"]


MonitorStatusInput: TypeAlias = Literal["active", "paused"]
MonitorStatusOutput: TypeAlias = Literal["active", "paused"]
MonitorTargetInput: TypeAlias = Union[
    "MonitorSearchTargetInput", "MonitorPageTargetInput", "MonitorAgentTargetInput"
]
MonitorTargetOutput: TypeAlias = Union[
    "MonitorSearchTargetOutput", "MonitorPageTargetOutput", "MonitorAgentTargetOutput"
]
MonitorTargetErrorInput: TypeAlias = "MonitorPageTargetErrorInput"
MonitorTargetErrorOutput: TypeAlias = "MonitorPageTargetErrorOutput"
MonitorTargetErrorCodeInput: TypeAlias = Literal[
    "invalid_url",
    "blocked",
    "no_content",
    "load_failed",
    "timeout",
    "fetch_unavailable",
    "http_status",
]
MonitorTargetErrorCodeOutput: TypeAlias = Literal[
    "invalid_url",
    "blocked",
    "no_content",
    "load_failed",
    "timeout",
    "fetch_unavailable",
    "http_status",
]
MonitorTargetRequestInput: TypeAlias = Union[
    "MonitorSearchTargetRequestInput",
    "MonitorPageTargetRequestInput",
    "MonitorAgentTargetRequestInput",
]
MonitorTargetRequestOutput: TypeAlias = Union[
    "MonitorSearchTargetRequestOutput",
    "MonitorPageTargetRequestOutput",
    "MonitorAgentTargetRequestOutput",
]
MonitorTargetsInput: TypeAlias = list["MonitorTargetRequestInput"]
MonitorTargetsOutput: TypeAlias = list["MonitorTargetRequestOutput"]
MonitorTimestampInput: TypeAlias = AwareDatetime
MonitorTimestampOutput: TypeAlias = str


class MonitorWebhookInput(BaseModel):
    events: list["MonitorEventTypeInput"]
    secret: Optional["MonitorWebhookSecretInput"] = None
    url: str


class MonitorWebhookOutput(BaseModel):
    events: list["MonitorEventTypeOutput"]
    secret: Optional["MonitorWebhookSecretOutput"] = None
    url: str


MonitorWebhookRequestInput: TypeAlias = Union[
    "MonitorWebhookRequestVariant1Input", None
]
MonitorWebhookRequestOutput: TypeAlias = Union[
    "MonitorWebhookRequestVariant1Output", None
]


class MonitorWebhookRequestVariant1Input(BaseModel):
    events: Optional[list["MonitorEventTypeInput"]] = None
    secret: Optional["MonitorWebhookSecretInput"] = None
    url: str


class MonitorWebhookRequestVariant1Output(BaseModel):
    events: Optional[list["MonitorEventTypeOutput"]] = None
    secret: Optional["MonitorWebhookSecretOutput"] = None
    url: str


MonitorWebhookSecretInput: TypeAlias = str
MonitorWebhookSecretOutput: TypeAlias = str


class MonitorWebhookTestInput(BaseModel):
    delivered: bool
    duration_ms: int
    error: Optional["MonitorWebhookTestErrorInput"] = None
    event_id: str
    object: Literal["monitor.webhook_test"]
    status_code: Optional[int] = None


class MonitorWebhookTestOutput(BaseModel):
    delivered: bool
    duration_ms: int
    error: Optional["MonitorWebhookTestErrorOutput"] = None
    event_id: str
    object: Literal["monitor.webhook_test"]
    status_code: Optional[int] = None


MonitorWebhookTestErrorInput: TypeAlias = Literal[
    "http_status",
    "timeout",
    "network_error",
    "tls_certificate",
    "blocked_address",
    "invalid_url",
    "send_failed",
]
MonitorWebhookTestErrorOutput: TypeAlias = Literal[
    "http_status",
    "timeout",
    "network_error",
    "tls_certificate",
    "blocked_address",
    "invalid_url",
    "send_failed",
]


class MonitorWebhookTestEventInput(BaseModel):
    data: "MonitorWebhookTestEventDataInput"
    id: "MonitorEventIdInput"
    object: "MonitorEventObjectInput"
    timestamp: "MonitorTimestampInput"
    type: Literal["monitor.webhook.test"]


class MonitorWebhookTestEventOutput(BaseModel):
    data: "MonitorWebhookTestEventDataOutput"
    id: "MonitorEventIdOutput"
    object: "MonitorEventObjectOutput"
    timestamp: "MonitorTimestampOutput"
    type: Literal["monitor.webhook.test"]


class MonitorWebhookTestEventDataInput(BaseModel):
    monitor: "EventMonitorInput"


class MonitorWebhookTestEventDataOutput(BaseModel):
    monitor: "EventMonitorOutput"


class NamespaceToolInput(BaseModel):
    description: str
    name: str
    tools: list["NamespaceToolDefInput"]
    type: Literal["namespace"]


class NamespaceToolOutput(BaseModel):
    description: str
    name: str
    tools: list["NamespaceToolDefOutput"]
    type: Literal["namespace"]


class NamespaceToolDefInput(BaseModel):
    description: Optional[str] = None
    name: str
    parameters: Optional[dict[str, Any]] = None
    type: Literal["function"]


class NamespaceToolDefOutput(BaseModel):
    description: Optional[str] = None
    name: str
    parameters: Optional[dict[str, Any]] = None
    type: Literal["function"]


OutputItemInput: TypeAlias = Union[
    "MessageOutputItemInput",
    "SearchResultsOutputItemInput",
    "ImageSearchResultsOutputItemInput",
    "PeopleSearchResultsOutputItemInput",
    "FinanceResultsOutputItemInput",
    "FetchUrlResultsOutputItemInput",
    "FunctionCallOutputItemInput",
    "ProgramOutputItemInput",
    "ProgramResultOutputItemInput",
    "McpListToolsOutputItemInput",
    "McpCallOutputItemInput",
    "McpApprovalRequestOutputItemInput",
    "ToolSearchOutputItemInput",
    "SkillLoadedOutputItemInput",
    "SandboxResultsOutputItemInput",
    "SandboxWriteFileOutputItemInput",
    "SandboxReadFileOutputItemInput",
    "SandboxEditFileOutputItemInput",
    "SandboxGrepOutputItemInput",
    "SandboxGlobOutputItemInput",
    "SandboxApplyPatchOutputItemInput",
    "ShareFileOutputItemInput",
    "UnknownOutputItemInput",
]
OutputItemOutput: TypeAlias = Union[
    "MessageOutputItemOutput",
    "SearchResultsOutputItemOutput",
    "ImageSearchResultsOutputItemOutput",
    "PeopleSearchResultsOutputItemOutput",
    "FinanceResultsOutputItemOutput",
    "FetchUrlResultsOutputItemOutput",
    "FunctionCallOutputItemOutput",
    "ProgramOutputItemOutput",
    "ProgramResultOutputItemOutput",
    "McpListToolsOutputItemOutput",
    "McpCallOutputItemOutput",
    "McpApprovalRequestOutputItemOutput",
    "ToolSearchOutputItemOutput",
    "SkillLoadedOutputItemOutput",
    "SandboxResultsOutputItemOutput",
    "SandboxWriteFileOutputItemOutput",
    "SandboxReadFileOutputItemOutput",
    "SandboxEditFileOutputItemOutput",
    "SandboxGrepOutputItemOutput",
    "SandboxGlobOutputItemOutput",
    "SandboxApplyPatchOutputItemOutput",
    "ShareFileOutputItemOutput",
    "UnknownOutputItemOutput",
]


class OutputItemAddedEventInput(BaseModel):
    item: "OutputItemInput"
    output_index: int
    sequence_number: int
    type: Literal["response.output_item.added"]


class OutputItemAddedEventOutput(BaseModel):
    item: "OutputItemOutput"
    output_index: int
    sequence_number: int
    type: Literal["response.output_item.added"]


class OutputItemDoneEventInput(BaseModel):
    item: "OutputItemInput"
    output_index: int
    sequence_number: int
    type: Literal["response.output_item.done"]


class OutputItemDoneEventOutput(BaseModel):
    item: "OutputItemOutput"
    output_index: int
    sequence_number: int
    type: Literal["response.output_item.done"]


class OutputTokensDetailsInput(BaseModel):
    reasoning_tokens: int


class OutputTokensDetailsOutput(BaseModel):
    reasoning_tokens: int


class ParameterSpecInput(BaseModel):
    additional_properties: Union[bool, None] = None
    properties: dict[str, Any]
    required: Union[list[str], None] = None
    type: str


class ParameterSpecOutput(BaseModel):
    additional_properties: Union[bool, None] = None
    properties: dict[str, Any]
    required: Union[list[str], None] = None
    type: str


class PausedEventMonitorInput(BaseModel):
    id: str
    metadata: dict[str, str]
    name: str
    pause_reason: "MonitorPauseReasonInput"
    status: Literal["paused"]


class PausedEventMonitorOutput(BaseModel):
    id: str
    metadata: dict[str, str]
    name: str
    pause_reason: "MonitorPauseReasonOutput"
    status: Literal["paused"]


class PeopleSearchResultsOutputItemInput(BaseModel):
    queries: Optional[list[str]] = None
    results: Optional[list["SearchResultInput"]]
    type: Literal["people_search_results"]


class PeopleSearchResultsOutputItemOutput(BaseModel):
    queries: Optional[list[str]] = None
    results: Optional[list["SearchResultOutput"]] = None
    type: Literal["people_search_results"]


class PeopleSearchToolInput(BaseModel):
    allowed_callers: Optional["AllowedToolCallersInput"] = None
    max_tokens: Optional[int] = None
    max_tokens_per_page: Optional[int] = None
    type: Literal["people_search"]


class PeopleSearchToolOutput(BaseModel):
    allowed_callers: Optional["AllowedToolCallersOutput"] = None
    max_tokens: Optional[int] = None
    max_tokens_per_page: Optional[int] = None
    type: Literal["people_search"]


class ProfileReferenceInput(BaseModel):
    id: str
    type: Literal["custom"]
    version: Optional[str] = None


class ProfileReferenceOutput(BaseModel):
    id: str
    type: Literal["custom"]
    version: Optional[str] = None


class ProgramOutputItemInput(BaseModel):
    call_id: str
    code: str
    fingerprint: str
    id: str
    type: Literal["program"]


class ProgramOutputItemOutput(BaseModel):
    call_id: str
    code: str
    fingerprint: str
    id: str
    type: Literal["program"]


class ProgramResultOutputItemInput(BaseModel):
    call_id: str
    id: str
    result: str
    status: Literal["completed", "incomplete"]
    type: Literal["program_output"]


class ProgramResultOutputItemOutput(BaseModel):
    call_id: str
    id: str
    result: str
    status: Literal["completed", "incomplete"]
    type: Literal["program_output"]


class ProgramToolCallerInput(BaseModel):
    caller_id: str
    type: Literal["program"]


class ProgramToolCallerOutput(BaseModel):
    caller_id: str
    type: Literal["program"]


class ProgrammaticToolCallingToolInput(BaseModel):
    type: Literal["programmatic_tool_calling"]


class ProgrammaticToolCallingToolOutput(BaseModel):
    type: Literal["programmatic_tool_calling"]


class PromptCacheBreakpointInput(BaseModel):
    mode: Literal["explicit"]


class PromptCacheBreakpointOutput(BaseModel):
    mode: Literal["explicit"]


class PromptCacheOptionsInput(BaseModel):
    mode: Optional[Literal["implicit", "explicit"]] = None
    ttl: Optional[str] = None


class PromptCacheOptionsOutput(BaseModel):
    mode: Optional[Literal["implicit", "explicit"]] = None
    ttl: Optional[str] = None


class ReasoningConfigInput(BaseModel):
    effort: Optional[
        Literal["none", "minimal", "low", "medium", "high", "xhigh", "max"]
    ] = None


class ReasoningConfigOutput(BaseModel):
    effort: Optional[
        Literal["none", "minimal", "low", "medium", "high", "xhigh", "max"]
    ] = None


class ReasoningInputItemInput(BaseModel):
    content: Optional[list["ReasoningTextInputInput"]] = None
    encrypted_content: Optional[str] = None
    id: Optional[str] = None
    status: Optional[Literal["in_progress", "completed", "incomplete"]] = None
    summary: list["ReasoningSummaryInputInput"]
    type: Literal["reasoning"]


class ReasoningInputItemOutput(BaseModel):
    content: Optional[list["ReasoningTextInputOutput"]] = None
    encrypted_content: Optional[str] = None
    id: Optional[str] = None
    status: Optional[Literal["in_progress", "completed", "incomplete"]] = None
    summary: list["ReasoningSummaryInputOutput"]
    type: Literal["reasoning"]


class ReasoningStartedEventInput(BaseModel):
    sequence_number: int
    thought: Optional[str] = None
    type: Literal["response.reasoning.started"]


class ReasoningStartedEventOutput(BaseModel):
    sequence_number: int
    thought: Optional[str] = None
    type: Literal["response.reasoning.started"]


class ReasoningStepInputInput(BaseModel):
    execute_python: Union["ExecutePythonStepDetailsInput", None] = None
    fetch_url_content: Union["FetchUrlContentStepDetailsInput", None] = None
    thought: str
    type: Union[str, None] = None
    web_search: Union["WebSearchStepDetailsInput", None] = None


class ReasoningStepInputOutput(BaseModel):
    execute_python: Union["ExecutePythonStepDetailsOutput", None] = None
    fetch_url_content: Union["FetchUrlContentStepDetailsOutput", None] = None
    thought: str
    type: Union[str, None] = None
    web_search: Union["WebSearchStepDetailsOutput", None] = None


class ReasoningStepOutputInput(BaseModel):
    execute_python: Union["ExecutePythonStepDetailsInput", None] = None
    fetch_url_content: Union["FetchUrlContentStepDetailsInput", None] = None
    thought: str
    type: Union[str, None] = None
    web_search: Union["WebSearchStepDetailsInput", None] = None


class ReasoningStepOutputOutput(BaseModel):
    execute_python: Union["ExecutePythonStepDetailsOutput", None] = None
    fetch_url_content: Union["FetchUrlContentStepDetailsOutput", None] = None
    thought: str
    type: Union[str, None] = None
    web_search: Union["WebSearchStepDetailsOutput", None] = None


class ReasoningStoppedEventInput(BaseModel):
    sequence_number: int
    thought: Optional[str] = None
    type: Literal["response.reasoning.stopped"]


class ReasoningStoppedEventOutput(BaseModel):
    sequence_number: int
    thought: Optional[str] = None
    type: Literal["response.reasoning.stopped"]


class ReasoningSummaryInputInput(BaseModel):
    text: str
    type: Literal["summary_text"]


class ReasoningSummaryInputOutput(BaseModel):
    text: str
    type: Literal["summary_text"]


class ReasoningTextInputInput(BaseModel):
    text: str
    type: Literal["reasoning_text"]


class ReasoningTextInputOutput(BaseModel):
    text: str
    type: Literal["reasoning_text"]


class RegexSchemaInput(BaseModel):
    description: Union[str, None] = None
    name: Union[str, None] = None
    regex: str
    strict: Union[bool, None] = None


class RegexSchemaOutput(BaseModel):
    description: Union[str, None] = None
    name: Union[str, None] = None
    regex: str
    strict: Union[bool, None] = None


RequireApprovalInput: TypeAlias = Union[
    Literal["always", "never"], "ApprovalFiltersInput", None
]
RequireApprovalOutput: TypeAlias = Union[
    Literal["always", "never"], "ApprovalFiltersOutput", None
]


class ResponseCompletedEventInput(BaseModel):
    response: Optional["ResponsesResponseInput"] = None
    sequence_number: int
    type: Literal["response.completed"]


class ResponseCompletedEventOutput(BaseModel):
    response: Optional["ResponsesResponseOutput"] = None
    sequence_number: int
    type: Literal["response.completed"]


class ResponseCreatedEventInput(BaseModel):
    response: Optional["ResponsesResponseInput"] = None
    sequence_number: int
    type: Literal["response.created"]


class ResponseCreatedEventOutput(BaseModel):
    response: Optional["ResponsesResponseOutput"] = None
    sequence_number: int
    type: Literal["response.created"]


class ResponseFailedEventInput(BaseModel):
    error: "ErrorInfoInput"
    sequence_number: int
    type: Literal["response.failed"]


class ResponseFailedEventOutput(BaseModel):
    error: "ErrorInfoOutput"
    sequence_number: int
    type: Literal["response.failed"]


class ResponseFileInput(BaseModel):
    bytes: int
    created_at: int
    filename: str
    id: str
    object: Literal["file"]


class ResponseFileOutput(BaseModel):
    bytes: int
    created_at: int
    filename: str
    id: str
    object: Literal["file"]


class ResponseFileListInput(BaseModel):
    data: list["ResponseFileInput"]
    object: Literal["list"]


class ResponseFileListOutput(BaseModel):
    data: list["ResponseFileOutput"]
    object: Literal["list"]


class ResponseFormatInput(BaseModel):
    json_schema: Optional["JSONSchemaFormatInput"] = None
    type: Literal["json_schema"]


class ResponseFormatOutput(BaseModel):
    json_schema: Optional["JSONSchemaFormatOutput"] = None
    type: Literal["json_schema"]


class ResponseFormatJSONSchemaInput(BaseModel):
    json_schema: "JSONSchemaInput"
    type: Literal["json_schema"]


class ResponseFormatJSONSchemaOutput(BaseModel):
    json_schema: "JSONSchemaOutput"
    type: Literal["json_schema"]


class ResponseFormatRegexInput(BaseModel):
    regex: "RegexSchemaInput"
    type: Literal["regex"]


class ResponseFormatRegexOutput(BaseModel):
    regex: "RegexSchemaOutput"
    type: Literal["regex"]


class ResponseFormatTextInput(BaseModel):
    type: Literal["text"]


class ResponseFormatTextOutput(BaseModel):
    type: Literal["text"]


class ResponseInProgressEventInput(BaseModel):
    response: Optional["ResponsesResponseInput"] = None
    sequence_number: int
    type: Literal["response.in_progress"]


class ResponseInProgressEventOutput(BaseModel):
    response: Optional["ResponsesResponseOutput"] = None
    sequence_number: int
    type: Literal["response.in_progress"]


class ResponseSandboxCreatedEventInput(BaseModel):
    container_id: str
    domain: str
    sequence_number: int
    type: Literal["response.sandbox.created"]


class ResponseSandboxCreatedEventOutput(BaseModel):
    container_id: str
    domain: str
    sequence_number: int
    type: Literal["response.sandbox.created"]


class ResponseSandboxResultsEventInput(BaseModel):
    call_id: str
    code: str
    container_id: Optional[str] = None
    language: Literal["python", "bash"]
    results: list["SandboxResultInput"]
    sequence_number: int
    status: Literal["in_progress", "completed", "failed", "timed_out"]
    type: Literal["response.sandbox.results"]


class ResponseSandboxResultsEventOutput(BaseModel):
    call_id: str
    code: str
    container_id: Optional[str] = None
    language: Literal["python", "bash"]
    results: list["SandboxResultOutput"]
    sequence_number: int
    status: Literal["in_progress", "completed", "failed", "timed_out"]
    type: Literal["response.sandbox.results"]


class ResponseSkillLoadedEventInput(BaseModel):
    name: str
    sequence_number: int
    type: Literal["response.skill.loaded"]


class ResponseSkillLoadedEventOutput(BaseModel):
    name: str
    sequence_number: int
    type: Literal["response.skill.loaded"]


ResponseStreamEventInput: TypeAlias = Union[
    "ResponseCreatedEventInput",
    "ResponseInProgressEventInput",
    "ResponseCompletedEventInput",
    "ResponseFailedEventInput",
    "OutputItemAddedEventInput",
    "OutputItemDoneEventInput",
    "TextDeltaEventInput",
    "TextDoneEventInput",
    "ReasoningStartedEventInput",
    "SearchQueriesEventInput",
    "SearchResultsEventInput",
    "ImageSearchQueriesEventInput",
    "ImageSearchResultsEventInput",
    "FetchUrlQueriesEventInput",
    "FetchUrlResultsEventInput",
    "ReasoningStoppedEventInput",
    "ResponseSkillLoadedEventInput",
    "ResponseSandboxCreatedEventInput",
    "ResponseSandboxResultsEventInput",
]
ResponseStreamEventOutput: TypeAlias = Union[
    "ResponseCreatedEventOutput",
    "ResponseInProgressEventOutput",
    "ResponseCompletedEventOutput",
    "ResponseFailedEventOutput",
    "OutputItemAddedEventOutput",
    "OutputItemDoneEventOutput",
    "TextDeltaEventOutput",
    "TextDoneEventOutput",
    "ReasoningStartedEventOutput",
    "SearchQueriesEventOutput",
    "SearchResultsEventOutput",
    "ImageSearchQueriesEventOutput",
    "ImageSearchResultsEventOutput",
    "FetchUrlQueriesEventOutput",
    "FetchUrlResultsEventOutput",
    "ReasoningStoppedEventOutput",
    "ResponseSkillLoadedEventOutput",
    "ResponseSandboxCreatedEventOutput",
    "ResponseSandboxResultsEventOutput",
]


class ResponsesCostInput(BaseModel):
    cache_creation_cost: Optional[float] = None
    cache_read_cost: Optional[float] = None
    currency: "CurrencyInput"
    input_cost: float
    output_cost: float
    tool_calls_cost: Optional[float] = None
    tool_calls_cost_details: Optional[dict[str, float]] = None
    total_cost: float


class ResponsesCostOutput(BaseModel):
    cache_creation_cost: Optional[float] = None
    cache_read_cost: Optional[float] = None
    currency: "CurrencyOutput"
    input_cost: float
    output_cost: float
    tool_calls_cost: Optional[float] = None
    tool_calls_cost_details: Optional[dict[str, float]] = None
    total_cost: float


ResponsesObjectTypeInput: TypeAlias = Literal["response"]
ResponsesObjectTypeOutput: TypeAlias = Literal["response"]


class ResponsesRequestInput(BaseModel):
    background: Union[bool, None] = None
    effort: Optional[str] = None
    input: "InputInput"
    instructions: Optional[str] = None
    language_preference: Optional[str] = None
    max_output_tokens: Optional[int] = None
    max_steps: Optional[int] = None
    model: Optional[str] = None
    models: Optional[list[str]] = None
    preset: Optional[str] = None
    "Deprecated: Use effort instead. If both are supplied, effort takes precedence when non-null."
    previous_response_id: Optional[str] = None
    profile: Optional["ProfileReferenceInput"] = None
    prompt_cache_key: Optional[str] = None
    prompt_cache_options: Optional["PromptCacheOptionsInput"] = None
    reasoning: Optional["ReasoningConfigInput"] = None
    response_format: Optional["ResponseFormatInput"] = None
    service_tier: Optional[Literal["auto", "default", "flex", "priority", "fast"]] = (
        None
    )
    skills: Optional[list["SkillInput"]] = None
    step_budget_reminder: Optional[bool] = None
    store: Optional[bool] = None
    stream: Optional[bool] = None
    temperature: Optional[float] = None
    tool_choice: Optional["ToolChoiceInput"] = None
    tools: Optional[list["ToolInput"]] = None
    top_p: Optional[float] = None


class ResponsesRequestOutput(BaseModel):
    background: Union[bool, None] = None
    effort: Optional[str] = None
    input: "InputOutput"
    instructions: Optional[str] = None
    language_preference: Optional[str] = None
    max_output_tokens: Optional[int] = None
    max_steps: Optional[int] = None
    model: Optional[str] = None
    models: Optional[list[str]] = None
    preset: Optional[str] = None
    "Deprecated: Use effort instead. If both are supplied, effort takes precedence when non-null."
    previous_response_id: Optional[str] = None
    profile: Optional["ProfileReferenceOutput"] = None
    prompt_cache_key: Optional[str] = None
    prompt_cache_options: Optional["PromptCacheOptionsOutput"] = None
    reasoning: Optional["ReasoningConfigOutput"] = None
    response_format: Optional["ResponseFormatOutput"] = None
    service_tier: Optional[Literal["auto", "default", "flex", "priority", "fast"]] = (
        None
    )
    skills: Optional[list["SkillOutput"]] = None
    step_budget_reminder: Optional[bool] = None
    store: Optional[bool] = None
    stream: Optional[bool] = None
    temperature: Optional[float] = None
    tool_choice: Optional["ToolChoiceOutput"] = None
    tools: Optional[list["ToolOutput"]] = None
    top_p: Optional[float] = None


class ResponsesResponseInput(BaseModel):
    background: Optional[bool] = None
    created_at: int
    effort: Optional[str] = None
    error: Optional["ErrorInfoInput"] = None
    id: str
    model: str
    object: "ResponsesObjectTypeInput"
    output: list["OutputItemInput"]
    preset: Optional[str] = None
    "Deprecated: Use effort instead. Contains the same configuration and version."
    previous_response_id: Union[str, None] = None
    prompt_cache_key: Union[str, None] = None
    service_tier: Optional[str] = None
    status: "StatusInput"
    store: Optional[bool] = None
    usage: Optional["ResponsesUsageInput"] = None


class ResponsesResponseOutput(BaseModel):
    background: Optional[bool] = None
    created_at: int
    effort: Optional[str] = None
    error: Optional["ErrorInfoOutput"] = None
    id: str
    model: str
    object: "ResponsesObjectTypeOutput"
    output: list["OutputItemOutput"]
    preset: Optional[str] = None
    "Deprecated: Use effort instead. Contains the same configuration and version."
    previous_response_id: Union[str, None] = None
    prompt_cache_key: Union[str, None] = None
    service_tier: Optional[str] = None
    status: "StatusOutput"
    store: Optional[bool] = None
    usage: Optional["ResponsesUsageOutput"] = None

    @property
    def output_text(self) -> str:
        return "".join(
            content.text
            for item in self.output
            if isinstance(item, MessageOutputItemOutput)
            for content in (item.content or [])
            if content.type == "output_text"
        )


class ResponsesUsageInput(BaseModel):
    cost: Optional["ResponsesCostInput"] = None
    input_tokens: int
    input_tokens_details: Optional["ResponsesUsageInputTokensDetailsInput"] = None
    output_tokens: int
    output_tokens_details: Optional["OutputTokensDetailsInput"] = None
    tool_calls_details: Optional[dict[str, "ToolCallDetailsInput"]] = None
    total_tokens: int


class ResponsesUsageOutput(BaseModel):
    cost: Optional["ResponsesCostOutput"] = None
    input_tokens: int
    input_tokens_details: Optional["ResponsesUsageInputTokensDetailsOutput"] = None
    output_tokens: int
    output_tokens_details: Optional["OutputTokensDetailsOutput"] = None
    tool_calls_details: Optional[dict[str, "ToolCallDetailsOutput"]] = None
    total_tokens: int


class ResponsesUsageInputTokensDetailsInput(BaseModel):
    cache_creation_input_tokens: Optional[int] = None
    cache_read_input_tokens: Optional[int] = None
    cached_tokens: Optional[int] = None


class ResponsesUsageInputTokensDetailsOutput(BaseModel):
    cache_creation_input_tokens: Optional[int] = None
    cache_read_input_tokens: Optional[int] = None
    cached_tokens: Optional[int] = None


RoleTypeInput: TypeAlias = Literal["assistant"]
RoleTypeOutput: TypeAlias = Literal["assistant"]


class SandboxApplyPatchOutputItemInput(BaseModel):
    added: Optional[list[str]] = None
    call_id: str
    deleted: Optional[list[str]] = None
    error: Optional[str] = None
    modified: Optional[list[str]] = None
    type: Literal["sandbox_apply_patch"]


class SandboxApplyPatchOutputItemOutput(BaseModel):
    added: Optional[list[str]] = None
    call_id: str
    deleted: Optional[list[str]] = None
    error: Optional[str] = None
    modified: Optional[list[str]] = None
    type: Literal["sandbox_apply_patch"]


class SandboxEditFileOutputItemInput(BaseModel):
    call_id: str
    error: Optional[str] = None
    file_path: Optional[str] = None
    message: Optional[str] = None
    type: Literal["sandbox_edit_file"]


class SandboxEditFileOutputItemOutput(BaseModel):
    call_id: str
    error: Optional[str] = None
    file_path: Optional[str] = None
    message: Optional[str] = None
    type: Literal["sandbox_edit_file"]


class SandboxGlobOutputItemInput(BaseModel):
    call_id: str
    count: Optional[int] = None
    error: Optional[str] = None
    files: Optional[list[str]] = None
    truncated: Optional[bool] = None
    type: Literal["sandbox_glob"]


class SandboxGlobOutputItemOutput(BaseModel):
    call_id: str
    count: Optional[int] = None
    error: Optional[str] = None
    files: Optional[list[str]] = None
    truncated: Optional[bool] = None
    type: Literal["sandbox_glob"]


class SandboxGrepOutputItemInput(BaseModel):
    call_id: str
    count: Optional[int] = None
    error: Optional[str] = None
    files: Optional[list[str]] = None
    truncated: Optional[bool] = None
    type: Literal["sandbox_grep"]


class SandboxGrepOutputItemOutput(BaseModel):
    call_id: str
    count: Optional[int] = None
    error: Optional[str] = None
    files: Optional[list[str]] = None
    truncated: Optional[bool] = None
    type: Literal["sandbox_grep"]


class SandboxReadFileOutputItemInput(BaseModel):
    call_id: str
    content: Optional[str] = None
    error: Optional[str] = None
    file_path: str
    start_line: Optional[int] = None
    total_lines: Optional[int] = None
    type: Literal["sandbox_read_file"]


class SandboxReadFileOutputItemOutput(BaseModel):
    call_id: str
    content: Optional[str] = None
    error: Optional[str] = None
    file_path: str
    start_line: Optional[int] = None
    total_lines: Optional[int] = None
    type: Literal["sandbox_read_file"]


class SandboxResultInput(BaseModel):
    duration_ms: int
    exit_code: int
    status: Literal["in_progress", "completed", "failed", "timed_out"]
    stderr: str
    stdout: str


class SandboxResultOutput(BaseModel):
    duration_ms: int
    exit_code: int
    status: Literal["in_progress", "completed", "failed", "timed_out"]
    stderr: str
    stdout: str


class SandboxResultsOutputItemInput(BaseModel):
    call_id: str
    code: str
    container_id: Optional[str] = None
    language: Literal["python", "bash"]
    results: list["SandboxResultInput"]
    status: Literal["in_progress", "completed", "failed", "timed_out"]
    type: Literal["sandbox_results"]


class SandboxResultsOutputItemOutput(BaseModel):
    call_id: str
    code: str
    container_id: Optional[str] = None
    language: Literal["python", "bash"]
    results: list["SandboxResultOutput"]
    status: Literal["in_progress", "completed", "failed", "timed_out"]
    type: Literal["sandbox_results"]


class SandboxToolInput(BaseModel):
    allowed_callers: Optional["AllowedToolCallersInput"] = None
    type: Literal["sandbox"]


class SandboxToolOutput(BaseModel):
    allowed_callers: Optional["AllowedToolCallersOutput"] = None
    type: Literal["sandbox"]


class SandboxWriteFileOutputItemInput(BaseModel):
    call_id: str
    error: Optional[str] = None
    file_path: str
    size_bytes: Optional[int] = None
    type: Literal["sandbox_write_file"]


class SandboxWriteFileOutputItemOutput(BaseModel):
    call_id: str
    error: Optional[str] = None
    file_path: str
    size_bytes: Optional[int] = None
    type: Literal["sandbox_write_file"]


class SearchDomainFilterInput(BaseModel):
    search_domain_filter: Optional[list[str]] = None


class SearchDomainFilterOutput(BaseModel):
    search_domain_filter: Optional[list[str]] = None


class SearchQueriesEventInput(BaseModel):
    queries: list[str]
    sequence_number: int
    thought: Optional[str] = None
    type: Literal["response.reasoning.search_queries"]


class SearchQueriesEventOutput(BaseModel):
    queries: list[str]
    sequence_number: int
    thought: Optional[str] = None
    type: Literal["response.reasoning.search_queries"]


SearchRecencyFilterInput: TypeAlias = Literal["hour", "day", "week", "month", "year"]
SearchRecencyFilterOutput: TypeAlias = Literal["hour", "day", "week", "month", "year"]


class SearchResultInput(BaseModel):
    date: Optional[str] = None
    id: int
    last_updated: Optional[str] = None
    snippet: str
    source: Optional["SearchSourceInput"] = None
    title: str
    url: str


class SearchResultOutput(BaseModel):
    date: Optional[str] = None
    id: int
    last_updated: Optional[str] = None
    snippet: str
    source: Optional["SearchSourceOutput"] = None
    title: str
    url: str


class SearchResultsEventInput(BaseModel):
    results: list["SearchResultInput"]
    sequence_number: int
    thought: Optional[str] = None
    type: Literal["response.reasoning.search_results"]
    usage: Optional["ResponsesUsageInput"] = None


class SearchResultsEventOutput(BaseModel):
    results: list["SearchResultOutput"]
    sequence_number: int
    thought: Optional[str] = None
    type: Literal["response.reasoning.search_results"]
    usage: Optional["ResponsesUsageOutput"] = None


class SearchResultsOutputItemInput(BaseModel):
    queries: Optional[list[str]] = None
    results: list["SearchResultInput"]
    type: Literal["search_results"]


class SearchResultsOutputItemOutput(BaseModel):
    queries: Optional[list[str]] = None
    results: list["SearchResultOutput"]
    type: Literal["search_results"]


SearchSourceInput: TypeAlias = Literal["web"]
SearchSourceOutput: TypeAlias = Literal["web"]


class ShareFileOutputItemInput(BaseModel):
    call_id: str
    error: Optional[str] = None
    file_id: Optional[str] = None
    filename: Optional[str] = None
    size_bytes: Optional[int] = None
    type: Literal["share_file"]
    url: Optional[str] = None


class ShareFileOutputItemOutput(BaseModel):
    call_id: str
    error: Optional[str] = None
    file_id: Optional[str] = None
    filename: Optional[str] = None
    size_bytes: Optional[int] = None
    type: Literal["share_file"]
    url: Optional[str] = None


SkillInput: TypeAlias = Union[
    "BuiltinSkillInput", "InlineSkillInput", "CustomSkillInput"
]
SkillOutput: TypeAlias = Union[
    "BuiltinSkillOutput", "InlineSkillOutput", "CustomSkillOutput"
]


class SkillBundleInput(BaseModel):
    file: FileInput


class SkillBundleOutput(BaseModel):
    file: str


class SkillDownloadInput(BaseModel):
    download_url: str
    name: Optional[str] = None
    revision: Optional[str] = None


class SkillDownloadOutput(BaseModel):
    download_url: str
    name: Optional[str] = None
    revision: Optional[str] = None


class SkillListInput(BaseModel):
    next_page_token: Optional[str] = None
    skills: list["SkillSummaryInput"]


class SkillListOutput(BaseModel):
    next_page_token: Optional[str] = None
    skills: list["SkillSummaryOutput"]


class SkillLoadedOutputItemInput(BaseModel):
    name: str
    type: Literal["skill_loaded"]


class SkillLoadedOutputItemOutput(BaseModel):
    name: str
    type: Literal["skill_loaded"]


class SkillRevisionInput(BaseModel):
    created_at: Optional[AwareDatetime] = None
    name: Optional[str] = None
    revision: str


class SkillRevisionOutput(BaseModel):
    created_at: Optional[str] = None
    name: Optional[str] = None
    revision: str


class SkillRevisionListInput(BaseModel):
    next_page_token: Optional[str] = None
    revisions: list["SkillRevisionInput"]


class SkillRevisionListOutput(BaseModel):
    next_page_token: Optional[str] = None
    revisions: list["SkillRevisionOutput"]


class SkillSummaryInput(BaseModel):
    created_at: Optional[AwareDatetime] = None
    name: Optional[str] = None
    revision: Optional[str] = None
    skill_id: str
    updated_at: Optional[AwareDatetime] = None


class SkillSummaryOutput(BaseModel):
    created_at: Optional[str] = None
    name: Optional[str] = None
    revision: Optional[str] = None
    skill_id: str
    updated_at: Optional[str] = None


StatusInput: TypeAlias = Literal[
    "completed", "failed", "in_progress", "queued", "cancelled", "requires_action"
]
StatusOutput: TypeAlias = Literal[
    "completed", "failed", "in_progress", "queued", "cancelled", "requires_action"
]


class TextDeltaEventInput(BaseModel):
    content_index: int
    delta: str
    item_id: str
    output_index: int
    sequence_number: int
    type: Literal["response.output_text.delta"]


class TextDeltaEventOutput(BaseModel):
    content_index: int
    delta: str
    item_id: str
    output_index: int
    sequence_number: int
    type: Literal["response.output_text.delta"]


class TextDoneEventInput(BaseModel):
    content_index: int
    item_id: str
    output_index: int
    sequence_number: int
    text: str
    type: Literal["response.output_text.done"]


class TextDoneEventOutput(BaseModel):
    content_index: int
    item_id: str
    output_index: int
    sequence_number: int
    text: str
    type: Literal["response.output_text.done"]


ToolInput: TypeAlias = Union[
    "ProgrammaticToolCallingToolInput",
    "WebSearchToolInput",
    "ImageSearchToolInput",
    "FetchUrlToolInput",
    "PeopleSearchToolInput",
    "FunctionToolInput",
    "FinanceSearchToolInput",
    "SandboxToolInput",
    "McpToolInput",
    "ConnectorToolInput",
    "BrowserToolInput",
]
ToolOutput: TypeAlias = Union[
    "ProgrammaticToolCallingToolOutput",
    "WebSearchToolOutput",
    "ImageSearchToolOutput",
    "FetchUrlToolOutput",
    "PeopleSearchToolOutput",
    "FunctionToolOutput",
    "FinanceSearchToolOutput",
    "SandboxToolOutput",
    "McpToolOutput",
    "ConnectorToolOutput",
    "BrowserToolOutput",
]


class ToolCallInput(BaseModel):
    function: Union["ToolCallFunctionInput", None] = None
    id: Union[str, None] = None
    type: Union[Literal["function"], None] = None


class ToolCallOutput(BaseModel):
    function: Union["ToolCallFunctionOutput", None] = None
    id: Union[str, None] = None
    type: Union[Literal["function"], None] = None


class ToolCallDetailsInput(BaseModel):
    cost_usd: Optional[float] = None
    duration_ms: Optional[int] = None
    invocation: Optional[int] = None
    token_usage: Optional[list["ToolCallTokenUsageInput"]] = None


class ToolCallDetailsOutput(BaseModel):
    cost_usd: Optional[float] = None
    duration_ms: Optional[int] = None
    invocation: Optional[int] = None
    token_usage: Optional[list["ToolCallTokenUsageOutput"]] = None


class ToolCallFunctionInput(BaseModel):
    arguments: Union[str, None] = None
    name: Union[str, None] = None


class ToolCallFunctionOutput(BaseModel):
    arguments: Union[str, None] = None
    name: Union[str, None] = None


class ToolCallTokenUsageInput(BaseModel):
    input_tokens: int
    input_tokens_details: "InputTokensDetailsInput"
    model: Optional[str] = None
    output_tokens: int
    output_tokens_details: "OutputTokensDetailsInput"


class ToolCallTokenUsageOutput(BaseModel):
    input_tokens: int
    input_tokens_details: "InputTokensDetailsOutput"
    model: Optional[str] = None
    output_tokens: int
    output_tokens_details: "OutputTokensDetailsOutput"


ToolChoiceInput: TypeAlias = Union[Literal["none", "auto", "required"], dict[str, Any]]
ToolChoiceOutput: TypeAlias = Union[Literal["none", "auto", "required"], dict[str, Any]]


class ToolSearchOutputItemInput(BaseModel):
    arguments: Optional[str] = None
    call_id: Union[str, None]
    execution: str
    id: str
    status: str
    tools: list["NamespaceToolInput"]
    type: Literal["tool_search_output"]


class ToolSearchOutputItemOutput(BaseModel):
    arguments: Optional[str] = None
    call_id: Union[str, None] = None
    execution: str
    id: str
    status: str
    tools: list["NamespaceToolOutput"]
    type: Literal["tool_search_output"]


class ToolSpecInput(BaseModel):
    function: "FunctionSpecInput"
    type: Literal["function"]


class ToolSpecOutput(BaseModel):
    function: "FunctionSpecOutput"
    type: Literal["function"]


class ToolUserLocationInput(BaseModel):
    city: Optional[str] = None
    country: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    region: Optional[str] = None


class ToolUserLocationOutput(BaseModel):
    city: Optional[str] = None
    country: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    region: Optional[str] = None


class URLInput(BaseModel):
    url: str


class URLOutput(BaseModel):
    url: str


class UnknownOutputItemInput(BaseModel):
    item_name: str
    payload: dict[str, Any]
    type: Literal["unknown"]


class UnknownOutputItemOutput(BaseModel):
    item_name: str
    payload: dict[str, Any]
    type: Literal["unknown"]


class UpdateMonitorRequestInput(BaseModel):
    goal: Union[str, None] = None
    metadata: Union[dict[str, str], None] = None
    name: Optional[str] = None
    schedule: Optional["MonitorScheduleRequestInput"] = None
    targets: Optional["MonitorTargetsInput"] = None
    webhook: Union["MonitorWebhookRequestInput", None] = None


class UpdateMonitorRequestOutput(BaseModel):
    goal: Union[str, None] = None
    metadata: Union[dict[str, str], None] = None
    name: Optional[str] = None
    schedule: Optional["MonitorScheduleRequestOutput"] = None
    targets: Optional["MonitorTargetsOutput"] = None
    webhook: Union["MonitorWebhookRequestOutput", None] = None


class UrlContentInput(BaseModel):
    snippet: str
    title: str
    url: str


class UrlContentOutput(BaseModel):
    snippet: str
    title: str
    url: str


class UsageInfoInput(BaseModel):
    citation_tokens: Union[int, None] = None
    completion_tokens: int
    cost: "CostInput"
    num_search_queries: Union[int, None] = None
    prompt_tokens: int
    reasoning_tokens: Union[int, None] = None
    search_context_size: Union[str, None] = None
    total_tokens: int


class UsageInfoOutput(BaseModel):
    citation_tokens: Union[int, None] = None
    completion_tokens: int
    cost: "CostOutput"
    num_search_queries: Union[int, None] = None
    prompt_tokens: int
    reasoning_tokens: Union[int, None] = None
    search_context_size: Union[str, None] = None
    total_tokens: int


class UserLocationInput(BaseModel):
    city: Union[str, None] = None
    country: Union[str, None] = None
    latitude: Union[float, None] = None
    longitude: Union[float, None] = None
    region: Union[str, None] = None


class UserLocationOutput(BaseModel):
    city: Union[str, None] = None
    country: Union[str, None] = None
    latitude: Union[float, None] = None
    longitude: Union[float, None] = None
    region: Union[str, None] = None


class ValidationErrorInput(BaseModel):
    loc: list[Union[str, int]]
    msg: str
    type: str


class ValidationErrorOutput(BaseModel):
    loc: list[Union[str, int]]
    msg: str
    type: str


class VideoURLInput(BaseModel):
    frame_interval: Optional[Union[str, int]] = None
    url: str


class VideoURLOutput(BaseModel):
    frame_interval: Optional[Union[str, int]] = None
    url: str


class WebSearchFiltersInput(BaseModel):
    search_domain_filter: Optional[list[str]] = None
    last_updated_after_filter: Optional["DateInput"] = None
    last_updated_before_filter: Optional["DateInput"] = None
    search_after_date_filter: Optional["DateInput"] = None
    search_before_date_filter: Optional["DateInput"] = None
    search_recency_filter: Optional["SearchRecencyFilterInput"] = None
    snapshot_as_of: Optional[AwareDatetime] = None


class WebSearchFiltersOutput(BaseModel):
    search_domain_filter: Optional[list[str]] = None
    last_updated_after_filter: Optional["DateOutput"] = None
    last_updated_before_filter: Optional["DateOutput"] = None
    search_after_date_filter: Optional["DateOutput"] = None
    search_before_date_filter: Optional["DateOutput"] = None
    search_recency_filter: Optional["SearchRecencyFilterOutput"] = None
    snapshot_as_of: Optional[str] = None


class WebSearchFiltersVariant3Input(BaseModel):
    snapshot_as_of: Optional[AwareDatetime] = None


class WebSearchFiltersVariant3Output(BaseModel):
    snapshot_as_of: Optional[str] = None


class WebSearchOptionsInput(BaseModel):
    image_results_enhanced_relevance: Optional[bool] = None
    search_context_size: Optional[Literal["low", "medium", "high"]] = None
    search_type: Union[Literal["fast", "pro", "auto"], None] = None
    user_location: Union["UserLocationInput", None] = None


class WebSearchOptionsOutput(BaseModel):
    image_results_enhanced_relevance: Optional[bool] = None
    search_context_size: Optional[Literal["low", "medium", "high"]] = None
    search_type: Union[Literal["fast", "pro", "auto"], None] = None
    user_location: Union["UserLocationOutput", None] = None


class WebSearchStepDetailsInput(BaseModel):
    search_keywords: list[str]
    search_results: list["ApiPublicSearchResultInput"]


class WebSearchStepDetailsOutput(BaseModel):
    search_keywords: list[str]
    search_results: list["ApiPublicSearchResultOutput"]


class WebSearchToolInput(BaseModel):
    allowed_callers: Optional["AllowedToolCallersInput"] = None
    filters: Optional["WebSearchFiltersInput"] = None
    max_results: Optional[int] = None
    max_tokens: Optional[int] = None
    max_tokens_per_page: Optional[int] = None
    search_context_size: Optional[Literal["low", "medium", "high"]] = None
    search_type: Optional[Literal["web", "fast"]] = None
    type: Literal["web_search"]
    user_location: Optional["ToolUserLocationInput"] = None


class WebSearchToolOutput(BaseModel):
    allowed_callers: Optional["AllowedToolCallersOutput"] = None
    filters: Optional["WebSearchFiltersOutput"] = None
    max_results: Optional[int] = None
    max_tokens: Optional[int] = None
    max_tokens_per_page: Optional[int] = None
    search_context_size: Optional[Literal["low", "medium", "high"]] = None
    search_type: Optional[Literal["web", "fast"]] = None
    type: Literal["web_search"]
    user_location: Optional["ToolUserLocationOutput"] = None


class ResponsesCancelResponseOutput(BaseModel):
    response_id: str
    status: Literal["cancelling"]


AnnotationInput.model_rebuild(_types_namespace=globals())
AnnotationOutput.model_rebuild(_types_namespace=globals())
ApiChatCompletionsRequestInput.model_rebuild(_types_namespace=globals())
ApiChatCompletionsRequestOutput.model_rebuild(_types_namespace=globals())
ApiPublicSearchResultInput.model_rebuild(_types_namespace=globals())
ApiPublicSearchResultOutput.model_rebuild(_types_namespace=globals())
ApiSearchPageInput.model_rebuild(_types_namespace=globals())
ApiSearchPageOutput.model_rebuild(_types_namespace=globals())
ApiSearchRequestInput.model_rebuild(_types_namespace=globals())
ApiSearchRequestOutput.model_rebuild(_types_namespace=globals())
ApiSearchResponseInput.model_rebuild(_types_namespace=globals())
ApiSearchResponseOutput.model_rebuild(_types_namespace=globals())
ApprovalFilterInput.model_rebuild(_types_namespace=globals())
ApprovalFilterOutput.model_rebuild(_types_namespace=globals())
ApprovalFiltersInput.model_rebuild(_types_namespace=globals())
ApprovalFiltersOutput.model_rebuild(_types_namespace=globals())
AsyncApiChatCompletionsRequestInput.model_rebuild(_types_namespace=globals())
AsyncApiChatCompletionsRequestOutput.model_rebuild(_types_namespace=globals())
AsyncApiChatCompletionsResponseInput.model_rebuild(_types_namespace=globals())
AsyncApiChatCompletionsResponseOutput.model_rebuild(_types_namespace=globals())
AsyncApiChatCompletionsResponseSummaryInput.model_rebuild(_types_namespace=globals())
AsyncApiChatCompletionsResponseSummaryOutput.model_rebuild(_types_namespace=globals())
BatchInput.model_rebuild(_types_namespace=globals())
BatchOutput.model_rebuild(_types_namespace=globals())
BatchCreateRequestInput.model_rebuild(_types_namespace=globals())
BatchCreateRequestOutput.model_rebuild(_types_namespace=globals())
BatchErrorInput.model_rebuild(_types_namespace=globals())
BatchErrorOutput.model_rebuild(_types_namespace=globals())
BatchErrorsInput.model_rebuild(_types_namespace=globals())
BatchErrorsOutput.model_rebuild(_types_namespace=globals())
BatchListInput.model_rebuild(_types_namespace=globals())
BatchListOutput.model_rebuild(_types_namespace=globals())
BatchRequestCountsInput.model_rebuild(_types_namespace=globals())
BatchRequestCountsOutput.model_rebuild(_types_namespace=globals())
BatchUsageInput.model_rebuild(_types_namespace=globals())
BatchUsageOutput.model_rebuild(_types_namespace=globals())
BatchUsageInputTokensDetailsInput.model_rebuild(_types_namespace=globals())
BatchUsageInputTokensDetailsOutput.model_rebuild(_types_namespace=globals())
BatchUsageOutputTokensDetailsInput.model_rebuild(_types_namespace=globals())
BatchUsageOutputTokensDetailsOutput.model_rebuild(_types_namespace=globals())
BrowserSessionResponseInput.model_rebuild(_types_namespace=globals())
BrowserSessionResponseOutput.model_rebuild(_types_namespace=globals())
BrowserToolInput.model_rebuild(_types_namespace=globals())
BrowserToolOutput.model_rebuild(_types_namespace=globals())
BuiltinSkillInput.model_rebuild(_types_namespace=globals())
BuiltinSkillOutput.model_rebuild(_types_namespace=globals())
ChatMessageInputInput.model_rebuild(_types_namespace=globals())
ChatMessageInputOutput.model_rebuild(_types_namespace=globals())
ChatMessageOutputInput.model_rebuild(_types_namespace=globals())
ChatMessageOutputOutput.model_rebuild(_types_namespace=globals())
ChatMessageContentFileChunkInput.model_rebuild(_types_namespace=globals())
ChatMessageContentFileChunkOutput.model_rebuild(_types_namespace=globals())
ChatMessageContentImageChunkInput.model_rebuild(_types_namespace=globals())
ChatMessageContentImageChunkOutput.model_rebuild(_types_namespace=globals())
ChatMessageContentPDFChunkInput.model_rebuild(_types_namespace=globals())
ChatMessageContentPDFChunkOutput.model_rebuild(_types_namespace=globals())
ChatMessageContentTextChunkInput.model_rebuild(_types_namespace=globals())
ChatMessageContentTextChunkOutput.model_rebuild(_types_namespace=globals())
ChatMessageContentVideoChunkInput.model_rebuild(_types_namespace=globals())
ChatMessageContentVideoChunkOutput.model_rebuild(_types_namespace=globals())
ChoiceInput.model_rebuild(_types_namespace=globals())
ChoiceOutput.model_rebuild(_types_namespace=globals())
CompletionResponseInput.model_rebuild(_types_namespace=globals())
CompletionResponseOutput.model_rebuild(_types_namespace=globals())
ConnectorToolInput.model_rebuild(_types_namespace=globals())
ConnectorToolOutput.model_rebuild(_types_namespace=globals())
ContentPartInput.model_rebuild(_types_namespace=globals())
ContentPartOutput.model_rebuild(_types_namespace=globals())
ContextCostInput.model_rebuild(_types_namespace=globals())
ContextCostOutput.model_rebuild(_types_namespace=globals())
ContextDocumentInput.model_rebuild(_types_namespace=globals())
ContextDocumentOutput.model_rebuild(_types_namespace=globals())
ContextHighlightsInput.model_rebuild(_types_namespace=globals())
ContextHighlightsOutput.model_rebuild(_types_namespace=globals())
ContextMarkdownOptionsInput.model_rebuild(_types_namespace=globals())
ContextMarkdownOptionsOutput.model_rebuild(_types_namespace=globals())
ContextMetadataInput.model_rebuild(_types_namespace=globals())
ContextMetadataOutput.model_rebuild(_types_namespace=globals())
ContextRequestInput.model_rebuild(_types_namespace=globals())
ContextRequestOutput.model_rebuild(_types_namespace=globals())
ContextResponseInput.model_rebuild(_types_namespace=globals())
ContextResponseOutput.model_rebuild(_types_namespace=globals())
ContextStatusInput.model_rebuild(_types_namespace=globals())
ContextStatusOutput.model_rebuild(_types_namespace=globals())
ContextUsageInput.model_rebuild(_types_namespace=globals())
ContextUsageOutput.model_rebuild(_types_namespace=globals())
ContextualizedEmbeddingObjectInput.model_rebuild(_types_namespace=globals())
ContextualizedEmbeddingObjectOutput.model_rebuild(_types_namespace=globals())
ContextualizedEmbeddingsRequestInput.model_rebuild(_types_namespace=globals())
ContextualizedEmbeddingsRequestOutput.model_rebuild(_types_namespace=globals())
ContextualizedEmbeddingsResponseInput.model_rebuild(_types_namespace=globals())
ContextualizedEmbeddingsResponseOutput.model_rebuild(_types_namespace=globals())
CostInput.model_rebuild(_types_namespace=globals())
CostOutput.model_rebuild(_types_namespace=globals())
CreateBrowserSessionRequestInput.model_rebuild(_types_namespace=globals())
CreateBrowserSessionRequestOutput.model_rebuild(_types_namespace=globals())
CreateMonitorRequestInput.model_rebuild(_types_namespace=globals())
CreateMonitorRequestOutput.model_rebuild(_types_namespace=globals())
CustomSkillInput.model_rebuild(_types_namespace=globals())
CustomSkillOutput.model_rebuild(_types_namespace=globals())
DateFiltersInput.model_rebuild(_types_namespace=globals())
DateFiltersOutput.model_rebuild(_types_namespace=globals())
DecisionChoiceAnswerInput.model_rebuild(_types_namespace=globals())
DecisionChoiceAnswerOutput.model_rebuild(_types_namespace=globals())
DecisionChoiceQuestionInput.model_rebuild(_types_namespace=globals())
DecisionChoiceQuestionOutput.model_rebuild(_types_namespace=globals())
DecisionFetchedResultInput.model_rebuild(_types_namespace=globals())
DecisionFetchedResultOutput.model_rebuild(_types_namespace=globals())
DecisionNoulAnswerInput.model_rebuild(_types_namespace=globals())
DecisionNoulAnswerOutput.model_rebuild(_types_namespace=globals())
DecisionNoulCriteriaInput.model_rebuild(_types_namespace=globals())
DecisionNoulCriteriaOutput.model_rebuild(_types_namespace=globals())
DecisionNoulQuestionInput.model_rebuild(_types_namespace=globals())
DecisionNoulQuestionOutput.model_rebuild(_types_namespace=globals())
DecisionScoreAnswerInput.model_rebuild(_types_namespace=globals())
DecisionScoreAnswerOutput.model_rebuild(_types_namespace=globals())
DecisionScoreQuestionInput.model_rebuild(_types_namespace=globals())
DecisionScoreQuestionOutput.model_rebuild(_types_namespace=globals())
DecisionSearchResultInput.model_rebuild(_types_namespace=globals())
DecisionSearchResultOutput.model_rebuild(_types_namespace=globals())
DecisionToolCallDetailsInput.model_rebuild(_types_namespace=globals())
DecisionToolCallDetailsOutput.model_rebuild(_types_namespace=globals())
DecisionUsageInput.model_rebuild(_types_namespace=globals())
DecisionUsageOutput.model_rebuild(_types_namespace=globals())
DecisionsRequestInput.model_rebuild(_types_namespace=globals())
DecisionsRequestOutput.model_rebuild(_types_namespace=globals())
DecisionsResponseInput.model_rebuild(_types_namespace=globals())
DecisionsResponseOutput.model_rebuild(_types_namespace=globals())
DeleteMonitorResponseInput.model_rebuild(_types_namespace=globals())
DeleteMonitorResponseOutput.model_rebuild(_types_namespace=globals())
EmbeddingObjectInput.model_rebuild(_types_namespace=globals())
EmbeddingObjectOutput.model_rebuild(_types_namespace=globals())
EmbeddingsRequestInput.model_rebuild(_types_namespace=globals())
EmbeddingsRequestOutput.model_rebuild(_types_namespace=globals())
EmbeddingsRequestInputVariant4ItemInput.model_rebuild(_types_namespace=globals())
EmbeddingsRequestInputVariant4ItemOutput.model_rebuild(_types_namespace=globals())
EmbeddingsResponseInput.model_rebuild(_types_namespace=globals())
EmbeddingsResponseOutput.model_rebuild(_types_namespace=globals())
EmbeddingsUsageInput.model_rebuild(_types_namespace=globals())
EmbeddingsUsageOutput.model_rebuild(_types_namespace=globals())
EmbeddingsUsageCostInput.model_rebuild(_types_namespace=globals())
EmbeddingsUsageCostOutput.model_rebuild(_types_namespace=globals())
ErrorInfoInput.model_rebuild(_types_namespace=globals())
ErrorInfoOutput.model_rebuild(_types_namespace=globals())
EventMonitorInput.model_rebuild(_types_namespace=globals())
EventMonitorOutput.model_rebuild(_types_namespace=globals())
ExecutePythonStepDetailsInput.model_rebuild(_types_namespace=globals())
ExecutePythonStepDetailsOutput.model_rebuild(_types_namespace=globals())
FetchUrlContentStepDetailsInput.model_rebuild(_types_namespace=globals())
FetchUrlContentStepDetailsOutput.model_rebuild(_types_namespace=globals())
FetchUrlQueriesEventInput.model_rebuild(_types_namespace=globals())
FetchUrlQueriesEventOutput.model_rebuild(_types_namespace=globals())
FetchUrlResultsEventInput.model_rebuild(_types_namespace=globals())
FetchUrlResultsEventOutput.model_rebuild(_types_namespace=globals())
FetchUrlResultsOutputItemInput.model_rebuild(_types_namespace=globals())
FetchUrlResultsOutputItemOutput.model_rebuild(_types_namespace=globals())
FetchUrlToolInput.model_rebuild(_types_namespace=globals())
FetchUrlToolOutput.model_rebuild(_types_namespace=globals())
FetchUrlToolFiltersInput.model_rebuild(_types_namespace=globals())
FetchUrlToolFiltersOutput.model_rebuild(_types_namespace=globals())
FileDeletedInput.model_rebuild(_types_namespace=globals())
FileDeletedOutput.model_rebuild(_types_namespace=globals())
FileObjectInput.model_rebuild(_types_namespace=globals())
FileObjectOutput.model_rebuild(_types_namespace=globals())
FileObjectListInput.model_rebuild(_types_namespace=globals())
FileObjectListOutput.model_rebuild(_types_namespace=globals())
FileUploadInput.model_rebuild(_types_namespace=globals())
FileUploadOutput.model_rebuild(_types_namespace=globals())
FinanceResultInput.model_rebuild(_types_namespace=globals())
FinanceResultOutput.model_rebuild(_types_namespace=globals())
FinanceResultsOutputItemInput.model_rebuild(_types_namespace=globals())
FinanceResultsOutputItemOutput.model_rebuild(_types_namespace=globals())
FinanceSearchToolInput.model_rebuild(_types_namespace=globals())
FinanceSearchToolOutput.model_rebuild(_types_namespace=globals())
FunctionCallInputInput.model_rebuild(_types_namespace=globals())
FunctionCallInputOutput.model_rebuild(_types_namespace=globals())
FunctionCallOutputImagePartInput.model_rebuild(_types_namespace=globals())
FunctionCallOutputImagePartOutput.model_rebuild(_types_namespace=globals())
FunctionCallOutputInputInput.model_rebuild(_types_namespace=globals())
FunctionCallOutputInputOutput.model_rebuild(_types_namespace=globals())
FunctionCallOutputItemInput.model_rebuild(_types_namespace=globals())
FunctionCallOutputItemOutput.model_rebuild(_types_namespace=globals())
FunctionCallOutputTextPartInput.model_rebuild(_types_namespace=globals())
FunctionCallOutputTextPartOutput.model_rebuild(_types_namespace=globals())
FunctionSpecInput.model_rebuild(_types_namespace=globals())
FunctionSpecOutput.model_rebuild(_types_namespace=globals())
FunctionToolInput.model_rebuild(_types_namespace=globals())
FunctionToolOutput.model_rebuild(_types_namespace=globals())
HTTPValidationErrorInput.model_rebuild(_types_namespace=globals())
HTTPValidationErrorOutput.model_rebuild(_types_namespace=globals())
ImageResultInput.model_rebuild(_types_namespace=globals())
ImageResultOutput.model_rebuild(_types_namespace=globals())
ImageSearchFiltersInput.model_rebuild(_types_namespace=globals())
ImageSearchFiltersOutput.model_rebuild(_types_namespace=globals())
ImageSearchQueriesEventInput.model_rebuild(_types_namespace=globals())
ImageSearchQueriesEventOutput.model_rebuild(_types_namespace=globals())
ImageSearchResultsEventInput.model_rebuild(_types_namespace=globals())
ImageSearchResultsEventOutput.model_rebuild(_types_namespace=globals())
ImageSearchResultsOutputItemInput.model_rebuild(_types_namespace=globals())
ImageSearchResultsOutputItemOutput.model_rebuild(_types_namespace=globals())
ImageSearchToolInput.model_rebuild(_types_namespace=globals())
ImageSearchToolOutput.model_rebuild(_types_namespace=globals())
InlineSkillInput.model_rebuild(_types_namespace=globals())
InlineSkillOutput.model_rebuild(_types_namespace=globals())
InputContentPartInput.model_rebuild(_types_namespace=globals())
InputContentPartOutput.model_rebuild(_types_namespace=globals())
InputMessageInput.model_rebuild(_types_namespace=globals())
InputMessageOutput.model_rebuild(_types_namespace=globals())
InputTokensDetailsInput.model_rebuild(_types_namespace=globals())
InputTokensDetailsOutput.model_rebuild(_types_namespace=globals())
JSONSchemaInput.model_rebuild(_types_namespace=globals())
JSONSchemaOutput.model_rebuild(_types_namespace=globals())
JSONSchemaFormatInput.model_rebuild(_types_namespace=globals())
JSONSchemaFormatOutput.model_rebuild(_types_namespace=globals())
ListAsyncApiChatCompletionsResponseInput.model_rebuild(_types_namespace=globals())
ListAsyncApiChatCompletionsResponseOutput.model_rebuild(_types_namespace=globals())
ManagedSkillInput.model_rebuild(_types_namespace=globals())
ManagedSkillOutput.model_rebuild(_types_namespace=globals())
McpApprovalRequestInputInput.model_rebuild(_types_namespace=globals())
McpApprovalRequestInputOutput.model_rebuild(_types_namespace=globals())
McpApprovalRequestOutputItemInput.model_rebuild(_types_namespace=globals())
McpApprovalRequestOutputItemOutput.model_rebuild(_types_namespace=globals())
McpApprovalResponseInputInput.model_rebuild(_types_namespace=globals())
McpApprovalResponseInputOutput.model_rebuild(_types_namespace=globals())
McpCallInputInput.model_rebuild(_types_namespace=globals())
McpCallInputOutput.model_rebuild(_types_namespace=globals())
McpCallOutputItemInput.model_rebuild(_types_namespace=globals())
McpCallOutputItemOutput.model_rebuild(_types_namespace=globals())
McpListToolsInputInput.model_rebuild(_types_namespace=globals())
McpListToolsInputOutput.model_rebuild(_types_namespace=globals())
McpListToolsOutputItemInput.model_rebuild(_types_namespace=globals())
McpListToolsOutputItemOutput.model_rebuild(_types_namespace=globals())
McpToolInput.model_rebuild(_types_namespace=globals())
McpToolOutput.model_rebuild(_types_namespace=globals())
McpToolDefInput.model_rebuild(_types_namespace=globals())
McpToolDefOutput.model_rebuild(_types_namespace=globals())
McpToolDefAnnotationsInput.model_rebuild(_types_namespace=globals())
McpToolDefAnnotationsOutput.model_rebuild(_types_namespace=globals())
MessageOutputItemInput.model_rebuild(_types_namespace=globals())
MessageOutputItemOutput.model_rebuild(_types_namespace=globals())
ModelInput.model_rebuild(_types_namespace=globals())
ModelOutput.model_rebuild(_types_namespace=globals())
ModelListInput.model_rebuild(_types_namespace=globals())
ModelListOutput.model_rebuild(_types_namespace=globals())
ModelPricingInput.model_rebuild(_types_namespace=globals())
ModelPricingOutput.model_rebuild(_types_namespace=globals())
MonitorInput.model_rebuild(_types_namespace=globals())
MonitorOutput.model_rebuild(_types_namespace=globals())
MonitorAgentFiltersInput.model_rebuild(_types_namespace=globals())
MonitorAgentFiltersOutput.model_rebuild(_types_namespace=globals())
MonitorAgentFiltersRequestInput.model_rebuild(_types_namespace=globals())
MonitorAgentFiltersRequestOutput.model_rebuild(_types_namespace=globals())
MonitorAgentProfileReferenceInput.model_rebuild(_types_namespace=globals())
MonitorAgentProfileReferenceOutput.model_rebuild(_types_namespace=globals())
MonitorAgentSourceInput.model_rebuild(_types_namespace=globals())
MonitorAgentSourceOutput.model_rebuild(_types_namespace=globals())
MonitorAgentTargetInput.model_rebuild(_types_namespace=globals())
MonitorAgentTargetOutput.model_rebuild(_types_namespace=globals())
MonitorAgentTargetRequestInput.model_rebuild(_types_namespace=globals())
MonitorAgentTargetRequestOutput.model_rebuild(_types_namespace=globals())
MonitorAgentUpdateChangeInput.model_rebuild(_types_namespace=globals())
MonitorAgentUpdateChangeOutput.model_rebuild(_types_namespace=globals())
MonitorChangesDetectedEventInput.model_rebuild(_types_namespace=globals())
MonitorChangesDetectedEventOutput.model_rebuild(_types_namespace=globals())
MonitorCreatedEventInput.model_rebuild(_types_namespace=globals())
MonitorCreatedEventOutput.model_rebuild(_types_namespace=globals())
MonitorCronScheduleInput.model_rebuild(_types_namespace=globals())
MonitorCronScheduleOutput.model_rebuild(_types_namespace=globals())
MonitorCronScheduleRequestInput.model_rebuild(_types_namespace=globals())
MonitorCronScheduleRequestOutput.model_rebuild(_types_namespace=globals())
MonitorDiffInput.model_rebuild(_types_namespace=globals())
MonitorDiffOutput.model_rebuild(_types_namespace=globals())
MonitorIntervalScheduleInput.model_rebuild(_types_namespace=globals())
MonitorIntervalScheduleOutput.model_rebuild(_types_namespace=globals())
MonitorIntervalScheduleRequestInput.model_rebuild(_types_namespace=globals())
MonitorIntervalScheduleRequestOutput.model_rebuild(_types_namespace=globals())
MonitorJudgeInput.model_rebuild(_types_namespace=globals())
MonitorJudgeOutput.model_rebuild(_types_namespace=globals())
MonitorJudgeRequestInput.model_rebuild(_types_namespace=globals())
MonitorJudgeRequestOutput.model_rebuild(_types_namespace=globals())
MonitorLastRunInput.model_rebuild(_types_namespace=globals())
MonitorLastRunOutput.model_rebuild(_types_namespace=globals())
MonitorListInput.model_rebuild(_types_namespace=globals())
MonitorListOutput.model_rebuild(_types_namespace=globals())
MonitorMetadataInput.model_rebuild(_types_namespace=globals())
MonitorMetadataOutput.model_rebuild(_types_namespace=globals())
MonitorPageChangeInput.model_rebuild(_types_namespace=globals())
MonitorPageChangeOutput.model_rebuild(_types_namespace=globals())
MonitorPageTargetInput.model_rebuild(_types_namespace=globals())
MonitorPageTargetOutput.model_rebuild(_types_namespace=globals())
MonitorPageTargetErrorInput.model_rebuild(_types_namespace=globals())
MonitorPageTargetErrorOutput.model_rebuild(_types_namespace=globals())
MonitorPageTargetRequestInput.model_rebuild(_types_namespace=globals())
MonitorPageTargetRequestOutput.model_rebuild(_types_namespace=globals())
MonitorPausedEventInput.model_rebuild(_types_namespace=globals())
MonitorPausedEventOutput.model_rebuild(_types_namespace=globals())
MonitorPausedEventDataInput.model_rebuild(_types_namespace=globals())
MonitorPausedEventDataOutput.model_rebuild(_types_namespace=globals())
MonitorRunInput.model_rebuild(_types_namespace=globals())
MonitorRunOutput.model_rebuild(_types_namespace=globals())
MonitorRunCompletedEventInput.model_rebuild(_types_namespace=globals())
MonitorRunCompletedEventOutput.model_rebuild(_types_namespace=globals())
MonitorRunCostInput.model_rebuild(_types_namespace=globals())
MonitorRunCostOutput.model_rebuild(_types_namespace=globals())
MonitorRunCountsInput.model_rebuild(_types_namespace=globals())
MonitorRunCountsOutput.model_rebuild(_types_namespace=globals())
MonitorRunErrorInput.model_rebuild(_types_namespace=globals())
MonitorRunErrorOutput.model_rebuild(_types_namespace=globals())
MonitorRunEventDataInput.model_rebuild(_types_namespace=globals())
MonitorRunEventDataOutput.model_rebuild(_types_namespace=globals())
MonitorRunListInput.model_rebuild(_types_namespace=globals())
MonitorRunListOutput.model_rebuild(_types_namespace=globals())
MonitorRunUsageInput.model_rebuild(_types_namespace=globals())
MonitorRunUsageOutput.model_rebuild(_types_namespace=globals())
MonitorRunWindowInput.model_rebuild(_types_namespace=globals())
MonitorRunWindowOutput.model_rebuild(_types_namespace=globals())
MonitorSearchFiltersInput.model_rebuild(_types_namespace=globals())
MonitorSearchFiltersOutput.model_rebuild(_types_namespace=globals())
MonitorSearchFiltersRequestInput.model_rebuild(_types_namespace=globals())
MonitorSearchFiltersRequestOutput.model_rebuild(_types_namespace=globals())
MonitorSearchResultChangeInput.model_rebuild(_types_namespace=globals())
MonitorSearchResultChangeOutput.model_rebuild(_types_namespace=globals())
MonitorSearchTargetInput.model_rebuild(_types_namespace=globals())
MonitorSearchTargetOutput.model_rebuild(_types_namespace=globals())
MonitorSearchTargetRequestInput.model_rebuild(_types_namespace=globals())
MonitorSearchTargetRequestOutput.model_rebuild(_types_namespace=globals())
MonitorWebhookInput.model_rebuild(_types_namespace=globals())
MonitorWebhookOutput.model_rebuild(_types_namespace=globals())
MonitorWebhookRequestVariant1Input.model_rebuild(_types_namespace=globals())
MonitorWebhookRequestVariant1Output.model_rebuild(_types_namespace=globals())
MonitorWebhookTestInput.model_rebuild(_types_namespace=globals())
MonitorWebhookTestOutput.model_rebuild(_types_namespace=globals())
MonitorWebhookTestEventInput.model_rebuild(_types_namespace=globals())
MonitorWebhookTestEventOutput.model_rebuild(_types_namespace=globals())
MonitorWebhookTestEventDataInput.model_rebuild(_types_namespace=globals())
MonitorWebhookTestEventDataOutput.model_rebuild(_types_namespace=globals())
NamespaceToolInput.model_rebuild(_types_namespace=globals())
NamespaceToolOutput.model_rebuild(_types_namespace=globals())
NamespaceToolDefInput.model_rebuild(_types_namespace=globals())
NamespaceToolDefOutput.model_rebuild(_types_namespace=globals())
OutputItemAddedEventInput.model_rebuild(_types_namespace=globals())
OutputItemAddedEventOutput.model_rebuild(_types_namespace=globals())
OutputItemDoneEventInput.model_rebuild(_types_namespace=globals())
OutputItemDoneEventOutput.model_rebuild(_types_namespace=globals())
OutputTokensDetailsInput.model_rebuild(_types_namespace=globals())
OutputTokensDetailsOutput.model_rebuild(_types_namespace=globals())
ParameterSpecInput.model_rebuild(_types_namespace=globals())
ParameterSpecOutput.model_rebuild(_types_namespace=globals())
PausedEventMonitorInput.model_rebuild(_types_namespace=globals())
PausedEventMonitorOutput.model_rebuild(_types_namespace=globals())
PeopleSearchResultsOutputItemInput.model_rebuild(_types_namespace=globals())
PeopleSearchResultsOutputItemOutput.model_rebuild(_types_namespace=globals())
PeopleSearchToolInput.model_rebuild(_types_namespace=globals())
PeopleSearchToolOutput.model_rebuild(_types_namespace=globals())
ProfileReferenceInput.model_rebuild(_types_namespace=globals())
ProfileReferenceOutput.model_rebuild(_types_namespace=globals())
ProgramOutputItemInput.model_rebuild(_types_namespace=globals())
ProgramOutputItemOutput.model_rebuild(_types_namespace=globals())
ProgramResultOutputItemInput.model_rebuild(_types_namespace=globals())
ProgramResultOutputItemOutput.model_rebuild(_types_namespace=globals())
ProgramToolCallerInput.model_rebuild(_types_namespace=globals())
ProgramToolCallerOutput.model_rebuild(_types_namespace=globals())
ProgrammaticToolCallingToolInput.model_rebuild(_types_namespace=globals())
ProgrammaticToolCallingToolOutput.model_rebuild(_types_namespace=globals())
PromptCacheBreakpointInput.model_rebuild(_types_namespace=globals())
PromptCacheBreakpointOutput.model_rebuild(_types_namespace=globals())
PromptCacheOptionsInput.model_rebuild(_types_namespace=globals())
PromptCacheOptionsOutput.model_rebuild(_types_namespace=globals())
ReasoningConfigInput.model_rebuild(_types_namespace=globals())
ReasoningConfigOutput.model_rebuild(_types_namespace=globals())
ReasoningInputItemInput.model_rebuild(_types_namespace=globals())
ReasoningInputItemOutput.model_rebuild(_types_namespace=globals())
ReasoningStartedEventInput.model_rebuild(_types_namespace=globals())
ReasoningStartedEventOutput.model_rebuild(_types_namespace=globals())
ReasoningStepInputInput.model_rebuild(_types_namespace=globals())
ReasoningStepInputOutput.model_rebuild(_types_namespace=globals())
ReasoningStepOutputInput.model_rebuild(_types_namespace=globals())
ReasoningStepOutputOutput.model_rebuild(_types_namespace=globals())
ReasoningStoppedEventInput.model_rebuild(_types_namespace=globals())
ReasoningStoppedEventOutput.model_rebuild(_types_namespace=globals())
ReasoningSummaryInputInput.model_rebuild(_types_namespace=globals())
ReasoningSummaryInputOutput.model_rebuild(_types_namespace=globals())
ReasoningTextInputInput.model_rebuild(_types_namespace=globals())
ReasoningTextInputOutput.model_rebuild(_types_namespace=globals())
RegexSchemaInput.model_rebuild(_types_namespace=globals())
RegexSchemaOutput.model_rebuild(_types_namespace=globals())
ResponseCompletedEventInput.model_rebuild(_types_namespace=globals())
ResponseCompletedEventOutput.model_rebuild(_types_namespace=globals())
ResponseCreatedEventInput.model_rebuild(_types_namespace=globals())
ResponseCreatedEventOutput.model_rebuild(_types_namespace=globals())
ResponseFailedEventInput.model_rebuild(_types_namespace=globals())
ResponseFailedEventOutput.model_rebuild(_types_namespace=globals())
ResponseFileInput.model_rebuild(_types_namespace=globals())
ResponseFileOutput.model_rebuild(_types_namespace=globals())
ResponseFileListInput.model_rebuild(_types_namespace=globals())
ResponseFileListOutput.model_rebuild(_types_namespace=globals())
ResponseFormatInput.model_rebuild(_types_namespace=globals())
ResponseFormatOutput.model_rebuild(_types_namespace=globals())
ResponseFormatJSONSchemaInput.model_rebuild(_types_namespace=globals())
ResponseFormatJSONSchemaOutput.model_rebuild(_types_namespace=globals())
ResponseFormatRegexInput.model_rebuild(_types_namespace=globals())
ResponseFormatRegexOutput.model_rebuild(_types_namespace=globals())
ResponseFormatTextInput.model_rebuild(_types_namespace=globals())
ResponseFormatTextOutput.model_rebuild(_types_namespace=globals())
ResponseInProgressEventInput.model_rebuild(_types_namespace=globals())
ResponseInProgressEventOutput.model_rebuild(_types_namespace=globals())
ResponseSandboxCreatedEventInput.model_rebuild(_types_namespace=globals())
ResponseSandboxCreatedEventOutput.model_rebuild(_types_namespace=globals())
ResponseSandboxResultsEventInput.model_rebuild(_types_namespace=globals())
ResponseSandboxResultsEventOutput.model_rebuild(_types_namespace=globals())
ResponseSkillLoadedEventInput.model_rebuild(_types_namespace=globals())
ResponseSkillLoadedEventOutput.model_rebuild(_types_namespace=globals())
ResponsesCostInput.model_rebuild(_types_namespace=globals())
ResponsesCostOutput.model_rebuild(_types_namespace=globals())
ResponsesRequestInput.model_rebuild(_types_namespace=globals())
ResponsesRequestOutput.model_rebuild(_types_namespace=globals())
ResponsesResponseInput.model_rebuild(_types_namespace=globals())
ResponsesResponseOutput.model_rebuild(_types_namespace=globals())
ResponsesUsageInput.model_rebuild(_types_namespace=globals())
ResponsesUsageOutput.model_rebuild(_types_namespace=globals())
ResponsesUsageInputTokensDetailsInput.model_rebuild(_types_namespace=globals())
ResponsesUsageInputTokensDetailsOutput.model_rebuild(_types_namespace=globals())
SandboxApplyPatchOutputItemInput.model_rebuild(_types_namespace=globals())
SandboxApplyPatchOutputItemOutput.model_rebuild(_types_namespace=globals())
SandboxEditFileOutputItemInput.model_rebuild(_types_namespace=globals())
SandboxEditFileOutputItemOutput.model_rebuild(_types_namespace=globals())
SandboxGlobOutputItemInput.model_rebuild(_types_namespace=globals())
SandboxGlobOutputItemOutput.model_rebuild(_types_namespace=globals())
SandboxGrepOutputItemInput.model_rebuild(_types_namespace=globals())
SandboxGrepOutputItemOutput.model_rebuild(_types_namespace=globals())
SandboxReadFileOutputItemInput.model_rebuild(_types_namespace=globals())
SandboxReadFileOutputItemOutput.model_rebuild(_types_namespace=globals())
SandboxResultInput.model_rebuild(_types_namespace=globals())
SandboxResultOutput.model_rebuild(_types_namespace=globals())
SandboxResultsOutputItemInput.model_rebuild(_types_namespace=globals())
SandboxResultsOutputItemOutput.model_rebuild(_types_namespace=globals())
SandboxToolInput.model_rebuild(_types_namespace=globals())
SandboxToolOutput.model_rebuild(_types_namespace=globals())
SandboxWriteFileOutputItemInput.model_rebuild(_types_namespace=globals())
SandboxWriteFileOutputItemOutput.model_rebuild(_types_namespace=globals())
SearchDomainFilterInput.model_rebuild(_types_namespace=globals())
SearchDomainFilterOutput.model_rebuild(_types_namespace=globals())
SearchQueriesEventInput.model_rebuild(_types_namespace=globals())
SearchQueriesEventOutput.model_rebuild(_types_namespace=globals())
SearchResultInput.model_rebuild(_types_namespace=globals())
SearchResultOutput.model_rebuild(_types_namespace=globals())
SearchResultsEventInput.model_rebuild(_types_namespace=globals())
SearchResultsEventOutput.model_rebuild(_types_namespace=globals())
SearchResultsOutputItemInput.model_rebuild(_types_namespace=globals())
SearchResultsOutputItemOutput.model_rebuild(_types_namespace=globals())
ShareFileOutputItemInput.model_rebuild(_types_namespace=globals())
ShareFileOutputItemOutput.model_rebuild(_types_namespace=globals())
SkillBundleInput.model_rebuild(_types_namespace=globals())
SkillBundleOutput.model_rebuild(_types_namespace=globals())
SkillDownloadInput.model_rebuild(_types_namespace=globals())
SkillDownloadOutput.model_rebuild(_types_namespace=globals())
SkillListInput.model_rebuild(_types_namespace=globals())
SkillListOutput.model_rebuild(_types_namespace=globals())
SkillLoadedOutputItemInput.model_rebuild(_types_namespace=globals())
SkillLoadedOutputItemOutput.model_rebuild(_types_namespace=globals())
SkillRevisionInput.model_rebuild(_types_namespace=globals())
SkillRevisionOutput.model_rebuild(_types_namespace=globals())
SkillRevisionListInput.model_rebuild(_types_namespace=globals())
SkillRevisionListOutput.model_rebuild(_types_namespace=globals())
SkillSummaryInput.model_rebuild(_types_namespace=globals())
SkillSummaryOutput.model_rebuild(_types_namespace=globals())
TextDeltaEventInput.model_rebuild(_types_namespace=globals())
TextDeltaEventOutput.model_rebuild(_types_namespace=globals())
TextDoneEventInput.model_rebuild(_types_namespace=globals())
TextDoneEventOutput.model_rebuild(_types_namespace=globals())
ToolCallInput.model_rebuild(_types_namespace=globals())
ToolCallOutput.model_rebuild(_types_namespace=globals())
ToolCallDetailsInput.model_rebuild(_types_namespace=globals())
ToolCallDetailsOutput.model_rebuild(_types_namespace=globals())
ToolCallFunctionInput.model_rebuild(_types_namespace=globals())
ToolCallFunctionOutput.model_rebuild(_types_namespace=globals())
ToolCallTokenUsageInput.model_rebuild(_types_namespace=globals())
ToolCallTokenUsageOutput.model_rebuild(_types_namespace=globals())
ToolSearchOutputItemInput.model_rebuild(_types_namespace=globals())
ToolSearchOutputItemOutput.model_rebuild(_types_namespace=globals())
ToolSpecInput.model_rebuild(_types_namespace=globals())
ToolSpecOutput.model_rebuild(_types_namespace=globals())
ToolUserLocationInput.model_rebuild(_types_namespace=globals())
ToolUserLocationOutput.model_rebuild(_types_namespace=globals())
URLInput.model_rebuild(_types_namespace=globals())
URLOutput.model_rebuild(_types_namespace=globals())
UnknownOutputItemInput.model_rebuild(_types_namespace=globals())
UnknownOutputItemOutput.model_rebuild(_types_namespace=globals())
UpdateMonitorRequestInput.model_rebuild(_types_namespace=globals())
UpdateMonitorRequestOutput.model_rebuild(_types_namespace=globals())
UrlContentInput.model_rebuild(_types_namespace=globals())
UrlContentOutput.model_rebuild(_types_namespace=globals())
UsageInfoInput.model_rebuild(_types_namespace=globals())
UsageInfoOutput.model_rebuild(_types_namespace=globals())
UserLocationInput.model_rebuild(_types_namespace=globals())
UserLocationOutput.model_rebuild(_types_namespace=globals())
ValidationErrorInput.model_rebuild(_types_namespace=globals())
ValidationErrorOutput.model_rebuild(_types_namespace=globals())
VideoURLInput.model_rebuild(_types_namespace=globals())
VideoURLOutput.model_rebuild(_types_namespace=globals())
WebSearchFiltersInput.model_rebuild(_types_namespace=globals())
WebSearchFiltersOutput.model_rebuild(_types_namespace=globals())
WebSearchFiltersVariant3Input.model_rebuild(_types_namespace=globals())
WebSearchFiltersVariant3Output.model_rebuild(_types_namespace=globals())
WebSearchOptionsInput.model_rebuild(_types_namespace=globals())
WebSearchOptionsOutput.model_rebuild(_types_namespace=globals())
WebSearchStepDetailsInput.model_rebuild(_types_namespace=globals())
WebSearchStepDetailsOutput.model_rebuild(_types_namespace=globals())
WebSearchToolInput.model_rebuild(_types_namespace=globals())
WebSearchToolOutput.model_rebuild(_types_namespace=globals())
ResponsesCancelResponseOutput.model_rebuild(_types_namespace=globals())
APIPublicSearchResult: TypeAlias = ApiPublicSearchResultOutput
Annotation: TypeAlias = AnnotationOutput
Batch: TypeAlias = BatchOutput
BatchCreateParams: TypeAlias = BatchCreateRequestInput
BatchListResponse: TypeAlias = BatchListOutput
BrowserSessionResponse: TypeAlias = BrowserSessionResponseOutput
ChatMessageInput: TypeAlias = ChatMessageInputInput
ChatMessageOutput: TypeAlias = ChatMessageOutputOutput
Choice: TypeAlias = ChoiceOutput
AsyncChatCompletionsCompletionCreateParams: TypeAlias = (
    AsyncApiChatCompletionsRequestInput
)
ChatCompletionsCompletionCreateParams: TypeAlias = ApiChatCompletionsRequestInput


class ChatCompletionsCompletionCreateParamsNonStreaming(BaseModel):
    _debug_pro_search: Optional[bool] = None
    _force_new_agent: Union[bool, None] = None
    _inputs: Union[list[int], None] = None
    _prompt_token_length: Union[int, None] = None
    best_of: Union[int, None] = None
    country: Union[str, None] = None
    cum_logprobs: Union[bool, None] = None
    disable_search: Union[bool, None] = None
    diverse_first_token: Union[bool, None] = None
    enable_search_classifier: Union[bool, None] = None
    file_workspace_id: Union[str, None] = None
    frequency_penalty: Union[float, None] = None
    has_image_url: Optional[bool] = None
    image_domain_filter: Union[list[str], None] = None
    image_format_filter: Union[list[str], None] = None
    language_preference: Union[str, None] = None
    last_updated_after_filter: Union[str, None] = None
    last_updated_before_filter: Union[str, None] = None
    latitude: Union[float, None] = None
    logprobs: Union[bool, None] = None
    longitude: Union[float, None] = None
    max_tokens: Union[int, None] = None
    messages: list["ChatMessageInputInput"]
    model: str
    n: Union[int, None] = None
    num_images: Optional[int] = None
    num_search_results: Optional[int] = None
    parallel_tool_calls: Union[bool, None] = None
    presence_penalty: Union[float, None] = None
    ranking_model: Union[str, None] = None
    reasoning_effort: Union[Literal["minimal", "low", "medium", "high"], None] = None
    response_format: Union[
        "ResponseFormatTextInput",
        "ResponseFormatJSONSchemaInput",
        "ResponseFormatRegexInput",
        None,
    ] = None
    response_formatting_locale: Union[str, None] = None
    response_metadata: Union[dict[str, Any], None] = None
    return_images: Union[bool, None] = None
    return_related_questions: Union[bool, None] = None
    safe_search: Union[bool, None] = None
    search_after_date_filter: Union[str, None] = None
    search_before_date_filter: Union[str, None] = None
    search_domain_filter: Union[list[str], None] = None
    search_internal_properties: Union[dict[str, Any], None] = None
    search_language_filter: Union[list[str], None] = None
    search_mode: Union[Literal["web", "academic", "sec"], None] = None
    search_recency_filter: Union[
        Literal["hour", "day", "week", "month", "year"], None
    ] = None
    search_tenant: Union[str, None] = None
    stop: Union[str, list[str], None] = None
    stream: Optional[Literal[False]] = None
    stream_mode: Optional[Literal["full", "concise"]] = None
    temperature: Union[float, None] = None
    thread_id: Union[str, None] = None
    tool_choice: Union[Literal["none", "auto", "required"], None] = None
    tools: Union[list["ToolSpecInput"], None] = None
    top_k: Union[int, None] = None
    top_logprobs: Union[int, None] = None
    top_p: Union[float, None] = None
    updated_after_timestamp: Union[int, None] = None
    updated_before_timestamp: Union[int, None] = None
    use_threads: Union[bool, None] = None
    user_original_query: Union[str, None] = None
    web_search_options: Optional["WebSearchOptionsInput"] = None


class ChatCompletionsCompletionCreateParamsStreaming(BaseModel):
    _debug_pro_search: Optional[bool] = None
    _force_new_agent: Union[bool, None] = None
    _inputs: Union[list[int], None] = None
    _prompt_token_length: Union[int, None] = None
    best_of: Union[int, None] = None
    country: Union[str, None] = None
    cum_logprobs: Union[bool, None] = None
    disable_search: Union[bool, None] = None
    diverse_first_token: Union[bool, None] = None
    enable_search_classifier: Union[bool, None] = None
    file_workspace_id: Union[str, None] = None
    frequency_penalty: Union[float, None] = None
    has_image_url: Optional[bool] = None
    image_domain_filter: Union[list[str], None] = None
    image_format_filter: Union[list[str], None] = None
    language_preference: Union[str, None] = None
    last_updated_after_filter: Union[str, None] = None
    last_updated_before_filter: Union[str, None] = None
    latitude: Union[float, None] = None
    logprobs: Union[bool, None] = None
    longitude: Union[float, None] = None
    max_tokens: Union[int, None] = None
    messages: list["ChatMessageInputInput"]
    model: str
    n: Union[int, None] = None
    num_images: Optional[int] = None
    num_search_results: Optional[int] = None
    parallel_tool_calls: Union[bool, None] = None
    presence_penalty: Union[float, None] = None
    ranking_model: Union[str, None] = None
    reasoning_effort: Union[Literal["minimal", "low", "medium", "high"], None] = None
    response_format: Union[
        "ResponseFormatTextInput",
        "ResponseFormatJSONSchemaInput",
        "ResponseFormatRegexInput",
        None,
    ] = None
    response_formatting_locale: Union[str, None] = None
    response_metadata: Union[dict[str, Any], None] = None
    return_images: Union[bool, None] = None
    return_related_questions: Union[bool, None] = None
    safe_search: Union[bool, None] = None
    search_after_date_filter: Union[str, None] = None
    search_before_date_filter: Union[str, None] = None
    search_domain_filter: Union[list[str], None] = None
    search_internal_properties: Union[dict[str, Any], None] = None
    search_language_filter: Union[list[str], None] = None
    search_mode: Union[Literal["web", "academic", "sec"], None] = None
    search_recency_filter: Union[
        Literal["hour", "day", "week", "month", "year"], None
    ] = None
    search_tenant: Union[str, None] = None
    stop: Union[str, list[str], None] = None
    stream: Literal[True]
    stream_mode: Optional[Literal["full", "concise"]] = None
    temperature: Union[float, None] = None
    thread_id: Union[str, None] = None
    tool_choice: Union[Literal["none", "auto", "required"], None] = None
    tools: Union[list["ToolSpecInput"], None] = None
    top_k: Union[int, None] = None
    top_logprobs: Union[int, None] = None
    top_p: Union[float, None] = None
    updated_after_timestamp: Union[int, None] = None
    updated_before_timestamp: Union[int, None] = None
    use_threads: Union[bool, None] = None
    user_original_query: Union[str, None] = None
    web_search_options: Optional["WebSearchOptionsInput"] = None


AsyncChatCompletionsCompletionCreateResponse: TypeAlias = (
    AsyncApiChatCompletionsResponseOutput
)


class AsyncChatCompletionsCompletionGetParams(BaseModel):
    x_client_env: Optional[str] = Field(None, alias="x-client-env")
    x_client_name: Optional[str] = Field(None, alias="x-client-name")
    x_created_at_epoch_seconds: Optional[str] = Field(
        None, alias="x-created-at-epoch-seconds"
    )
    x_request_time: Optional[str] = Field(None, alias="x-request-time")
    x_usage_tier: Optional[str] = Field(None, alias="x-usage-tier")
    x_user_id: Optional[str] = Field(None, alias="x-user-id")
    api_request: str
    local_mode: Optional[bool] = None


AsyncChatCompletionsCompletionGetResponse: TypeAlias = (
    AsyncApiChatCompletionsResponseOutput
)
AsyncChatCompletionsCompletionListResponse: TypeAlias = (
    ListAsyncApiChatCompletionsResponseOutput
)
ContentPart: TypeAlias = ContentPartOutput
ContextCreateParams: TypeAlias = ContextRequestInput
ContextCreateResponse: TypeAlias = ContextResponseOutput
ContextDocument: TypeAlias = ContextDocumentOutput
ContextMetadata: TypeAlias = ContextMetadataOutput
ContextStatus: TypeAlias = ContextStatusOutput
ContextualizedEmbeddingCreateParams: TypeAlias = ContextualizedEmbeddingsRequestInput
ContextualizedEmbeddingCreateResponse: TypeAlias = (
    ContextualizedEmbeddingsResponseOutput
)
ContextualizedEmbeddingObject: TypeAlias = ContextualizedEmbeddingObjectOutput
DecisionAnswer: TypeAlias = DecisionAnswerOutput
DecisionCreateParams: TypeAlias = DecisionsRequestInput
DecisionCreateResponse: TypeAlias = DecisionsResponseOutput
DecisionQuestion: TypeAlias = DecisionQuestionInput
EmbeddingCreateParams: TypeAlias = EmbeddingsRequestInput
EmbeddingCreateResponse: TypeAlias = EmbeddingsResponseOutput
EmbeddingObject: TypeAlias = EmbeddingObjectOutput
EmbeddingsUsage: TypeAlias = EmbeddingsUsageOutput
ErrorInfo: TypeAlias = ErrorInfoOutput


class ResponsesFilesFileContentParams(BaseModel):
    file_id: str
    response_id: str


FileCreateParams: TypeAlias = FileUploadInput
FileDeleted: TypeAlias = FileDeletedOutput
FileListResponse: TypeAlias = FileObjectListOutput
FileObject: TypeAlias = FileObjectOutput
FunctionCallOutputItem: TypeAlias = FunctionCallOutputItemOutput
FunctionTool: TypeAlias = FunctionToolInput
ImageResult: TypeAlias = ImageResultOutput
ImageSearchResultsOutputItem: TypeAlias = ImageSearchResultsOutputItemOutput
ImageSearchTool: TypeAlias = ImageSearchToolInput
InputItem: TypeAlias = InputItemInput
JsonSchemaFormat: TypeAlias = JSONSchemaFormatInput
ManagedSkill: TypeAlias = ManagedSkillOutput
Model: TypeAlias = ModelOutput
ModelListResponse: TypeAlias = ModelListOutput
Monitor: TypeAlias = MonitorOutput
MonitorChangesDetectedEvent: TypeAlias = MonitorChangesDetectedEventOutput
MonitorCreateParams: TypeAlias = CreateMonitorRequestInput
MonitorCreatedEvent: TypeAlias = MonitorCreatedEventOutput
MonitorDeleteResponse: TypeAlias = DeleteMonitorResponseOutput
MonitorEvent: TypeAlias = MonitorEventOutput
MonitorListResponse: TypeAlias = MonitorListOutput
MonitorPausedEvent: TypeAlias = MonitorPausedEventOutput
MonitorRun: TypeAlias = MonitorRunOutput
MonitorRunCompletedEvent: TypeAlias = MonitorRunCompletedEventOutput
MonitorRunListResponse: TypeAlias = MonitorRunListOutput
MonitorUpdateParams: TypeAlias = UpdateMonitorRequestInput
MonitorWebhookTestEvent: TypeAlias = MonitorWebhookTestEventOutput
MonitorWebhookTestResponse: TypeAlias = MonitorWebhookTestOutput
OutputItem: TypeAlias = OutputItemOutput
ProgramOutputItem: TypeAlias = ProgramOutputItemOutput
ProgramResultOutputItem: TypeAlias = ProgramResultOutputItemOutput
ProgrammaticToolCallingTool: TypeAlias = ProgrammaticToolCallingToolInput
ResponseCancelResponse: TypeAlias = ResponsesCancelResponseOutput
ResponseCreateParams: TypeAlias = ResponsesRequestInput


class ResponsesResponseCreateParamsNonStreaming(BaseModel):
    background: Union[bool, None] = None
    effort: Optional[str] = None
    input: "InputInput"
    instructions: Optional[str] = None
    language_preference: Optional[str] = None
    max_output_tokens: Optional[int] = None
    max_steps: Optional[int] = None
    model: Optional[str] = None
    models: Optional[list[str]] = None
    preset: Optional[str] = None
    "Deprecated: Use effort instead. If both are supplied, effort takes precedence when non-null."
    previous_response_id: Optional[str] = None
    profile: Optional["ProfileReferenceInput"] = None
    prompt_cache_key: Optional[str] = None
    prompt_cache_options: Optional["PromptCacheOptionsInput"] = None
    reasoning: Optional["ReasoningConfigInput"] = None
    response_format: Optional["ResponseFormatInput"] = None
    service_tier: Optional[Literal["auto", "default", "flex", "priority", "fast"]] = (
        None
    )
    skills: Optional[list["SkillInput"]] = None
    step_budget_reminder: Optional[bool] = None
    store: Optional[bool] = None
    stream: Literal[False] = False
    temperature: Optional[float] = None
    tool_choice: Optional["ToolChoiceInput"] = None
    tools: Optional[list["ToolInput"]] = None
    top_p: Optional[float] = None


class ResponsesResponseCreateParamsStreaming(BaseModel):
    background: Union[bool, None] = None
    effort: Optional[str] = None
    input: "InputInput"
    instructions: Optional[str] = None
    language_preference: Optional[str] = None
    max_output_tokens: Optional[int] = None
    max_steps: Optional[int] = None
    model: Optional[str] = None
    models: Optional[list[str]] = None
    preset: Optional[str] = None
    "Deprecated: Use effort instead. If both are supplied, effort takes precedence when non-null."
    previous_response_id: Optional[str] = None
    profile: Optional["ProfileReferenceInput"] = None
    prompt_cache_key: Optional[str] = None
    prompt_cache_options: Optional["PromptCacheOptionsInput"] = None
    reasoning: Optional["ReasoningConfigInput"] = None
    response_format: Optional["ResponseFormatInput"] = None
    service_tier: Optional[Literal["auto", "default", "flex", "priority", "fast"]] = (
        None
    )
    skills: Optional[list["SkillInput"]] = None
    step_budget_reminder: Optional[bool] = None
    store: Optional[bool] = None
    stream: Literal[True]
    temperature: Optional[float] = None
    tool_choice: Optional["ToolChoiceInput"] = None
    tools: Optional[list["ToolInput"]] = None
    top_p: Optional[float] = None


ResponseCreateResponse: TypeAlias = ResponsesResponseOutput
ResponseFile: TypeAlias = ResponseFileOutput
ResponseFileList: TypeAlias = ResponseFileListOutput
ResponseFormat: TypeAlias = ResponseFormatInput
ResponseRetrieveResponse: TypeAlias = ResponsesResponseOutput
ResponseStreamChunk: TypeAlias = ResponseStreamEventOutput
ResponsesCreateParams: TypeAlias = ResponsesRequestInput
ResponsesUsage: TypeAlias = ResponsesUsageOutput
SearchCreateParams: TypeAlias = ApiSearchRequestInput
SearchCreateResponse: TypeAlias = ApiSearchResponseOutput
SearchResult: TypeAlias = SearchResultOutput
BrowserSessionsSessionCreateParams: TypeAlias = CreateBrowserSessionRequestInput
SkillDownloadResponse: TypeAlias = SkillDownloadOutput
SkillListResponse: TypeAlias = SkillListOutput
SkillRevision: TypeAlias = SkillRevisionOutput
SkillRevisionListResponse: TypeAlias = SkillRevisionListOutput
SkillUploadParams: TypeAlias = SkillBundleInput
StreamChunk: TypeAlias = CompletionResponseOutput
UsageInfo: TypeAlias = UsageInfoOutput
UserLocation: TypeAlias = UserLocationInput
WebSearchOptions: TypeAlias = WebSearchOptionsInput
ChatCompletionsCompletionCreateParamsNonStreaming.model_rebuild(
    _types_namespace=globals()
)
ChatCompletionsCompletionCreateParamsStreaming.model_rebuild(_types_namespace=globals())
AsyncChatCompletionsCompletionGetParams.model_rebuild(_types_namespace=globals())
ResponsesFilesFileContentParams.model_rebuild(_types_namespace=globals())
ResponsesResponseCreateParamsNonStreaming.model_rebuild(_types_namespace=globals())
ResponsesResponseCreateParamsStreaming.model_rebuild(_types_namespace=globals())


class AsyncChatCompletionsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncChatCompletionsResourceWithRawResponse:
        return AsyncChatCompletionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(
        self,
    ) -> AsyncChatCompletionsResourceWithStreamingResponse:
        return AsyncChatCompletionsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        request: Union["ApiChatCompletionsRequestInput", Mapping[str, object]],
        idempotency_key: Union[Union[str, None], Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "AsyncApiChatCompletionsResponseOutput":
        _body = AsyncApiChatCompletionsRequestInput.model_validate(
            _without_omitted({"idempotency_key": idempotency_key, "request": request})
        )
        _body_data = _body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "AsyncApiChatCompletionsResponseOutput",
            self._post(
                "/async/chat/completions",
                cast_to=AsyncApiChatCompletionsResponseOutput,
                body=_body_data,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    def get(
        self,
        api_request: str,
        *,
        local_mode: Union[bool, Omit] = omit,
        x_client_env: Union[str, Omit] = omit,
        x_client_name: Union[str, Omit] = omit,
        x_created_at_epoch_seconds: Union[str, Omit] = omit,
        x_request_time: Union[str, Omit] = omit,
        x_usage_tier: Union[str, Omit] = omit,
        x_user_id: Union[str, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "AsyncApiChatCompletionsResponseOutput":
        if api_request is None or (
            isinstance(api_request, str) and not str.__str__(api_request)
        ):
            raise ValueError(
                "Expected a non-empty value for `api_request` but received "
                + repr(api_request)
            )
        _query_parameters = _without_omitted({"local_mode": local_mode})
        _header_parameters = _without_omitted_headers(
            {
                "x-client-env": x_client_env,
                "x-client-name": x_client_name,
                "x-created-at-epoch-seconds": x_created_at_epoch_seconds,
                "x-request-time": x_request_time,
                "x-usage-tier": x_usage_tier,
                "x-user-id": x_user_id,
            }
        )
        _result = cast(
            "AsyncApiChatCompletionsResponseOutput",
            self._get(
                "/async/chat/completions/{api_request}".format(
                    api_request=_path_segment(api_request)
                ),
                cast_to=AsyncApiChatCompletionsResponseOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    def list(
        self,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "ListAsyncApiChatCompletionsResponseOutput":
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "ListAsyncApiChatCompletionsResponseOutput",
            self._get(
                "/async/chat/completions",
                cast_to=ListAsyncApiChatCompletionsResponseOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class AsyncChatResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncChatResourceWithRawResponse:
        return AsyncChatResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncChatResourceWithStreamingResponse:
        return AsyncChatResourceWithStreamingResponse(self)

    @cached_property
    def completions(self) -> AsyncChatCompletionsResource:
        return AsyncChatCompletionsResource(self._client)


class BrowserSessionsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> BrowserSessionsResourceWithRawResponse:
        return BrowserSessionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> BrowserSessionsResourceWithStreamingResponse:
        return BrowserSessionsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "BrowserSessionResponseOutput":
        _body = CreateBrowserSessionRequestInput.model_validate(_without_omitted({}))
        _body_data = _body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "BrowserSessionResponseOutput",
            self._post(
                "/v1/browser/sessions",
                cast_to=BrowserSessionResponseOutput,
                body=_body_data,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    def delete(
        self,
        session_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> None:
        if session_id is None or (
            isinstance(session_id, str) and not str.__str__(session_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `session_id` but received "
                + repr(session_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            None,
            self._delete(
                "/v1/browser/sessions/{session_id}".format(
                    session_id=_path_segment(session_id)
                ),
                cast_to=NoneType,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class ChatCompletionsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ChatCompletionsResourceWithRawResponse:
        return ChatCompletionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ChatCompletionsResourceWithStreamingResponse:
        return ChatCompletionsResourceWithStreamingResponse(self)

    @overload
    def create(
        self,
        *,
        messages: Sequence[Union["ChatMessageInputInput", Mapping[str, object]]],
        model: str,
        _debug_pro_search: Union[bool, Omit] = omit,
        _force_new_agent: Union[Union[bool, None], Omit] = omit,
        _inputs: Union[Union[Sequence[int], None], Omit] = omit,
        _prompt_token_length: Union[Union[int, None], Omit] = omit,
        best_of: Union[Union[int, None], Omit] = omit,
        country: Union[Union[str, None], Omit] = omit,
        cum_logprobs: Union[Union[bool, None], Omit] = omit,
        disable_search: Union[Union[bool, None], Omit] = omit,
        diverse_first_token: Union[Union[bool, None], Omit] = omit,
        enable_search_classifier: Union[Union[bool, None], Omit] = omit,
        file_workspace_id: Union[Union[str, None], Omit] = omit,
        frequency_penalty: Union[Union[float, None], Omit] = omit,
        has_image_url: Union[bool, Omit] = omit,
        image_domain_filter: Union[Union[Sequence[str], None], Omit] = omit,
        image_format_filter: Union[Union[Sequence[str], None], Omit] = omit,
        language_preference: Union[Union[str, None], Omit] = omit,
        last_updated_after_filter: Union[Union[str, None], Omit] = omit,
        last_updated_before_filter: Union[Union[str, None], Omit] = omit,
        latitude: Union[Union[float, None], Omit] = omit,
        logprobs: Union[Union[bool, None], Omit] = omit,
        longitude: Union[Union[float, None], Omit] = omit,
        max_tokens: Union[Union[int, None], Omit] = omit,
        n: Union[Union[int, None], Omit] = omit,
        num_images: Union[int, Omit] = omit,
        num_search_results: Union[int, Omit] = omit,
        parallel_tool_calls: Union[Union[bool, None], Omit] = omit,
        presence_penalty: Union[Union[float, None], Omit] = omit,
        ranking_model: Union[Union[str, None], Omit] = omit,
        reasoning_effort: Union[
            Union[Literal["minimal", "low", "medium", "high"], None], Omit
        ] = omit,
        response_format: Union[
            Union[
                Union["ResponseFormatTextInput", Mapping[str, object]],
                Union["ResponseFormatJSONSchemaInput", Mapping[str, object]],
                Union["ResponseFormatRegexInput", Mapping[str, object]],
                None,
            ],
            Omit,
        ] = omit,
        response_formatting_locale: Union[Union[str, None], Omit] = omit,
        response_metadata: Union[Union[dict[str, Any], None], Omit] = omit,
        return_images: Union[Union[bool, None], Omit] = omit,
        return_related_questions: Union[Union[bool, None], Omit] = omit,
        safe_search: Union[Union[bool, None], Omit] = omit,
        search_after_date_filter: Union[Union[str, None], Omit] = omit,
        search_before_date_filter: Union[Union[str, None], Omit] = omit,
        search_domain_filter: Union[Union[Sequence[str], None], Omit] = omit,
        search_internal_properties: Union[Union[dict[str, Any], None], Omit] = omit,
        search_language_filter: Union[Union[Sequence[str], None], Omit] = omit,
        search_mode: Union[Union[Literal["web", "academic", "sec"], None], Omit] = omit,
        search_recency_filter: Union[
            Union[Literal["hour", "day", "week", "month", "year"], None], Omit
        ] = omit,
        search_tenant: Union[Union[str, None], Omit] = omit,
        stop: Union[Union[str, Sequence[str], None], Omit] = omit,
        stream: Union[Literal[False], Omit] = omit,
        stream_mode: Union[Literal["full", "concise"], Omit] = omit,
        temperature: Union[Union[float, None], Omit] = omit,
        thread_id: Union[Union[str, None], Omit] = omit,
        tool_choice: Union[
            Union[Literal["none", "auto", "required"], None], Omit
        ] = omit,
        tools: Union[
            Union[Sequence[Union["ToolSpecInput", Mapping[str, object]]], None], Omit
        ] = omit,
        top_k: Union[Union[int, None], Omit] = omit,
        top_logprobs: Union[Union[int, None], Omit] = omit,
        top_p: Union[Union[float, None], Omit] = omit,
        updated_after_timestamp: Union[Union[int, None], Omit] = omit,
        updated_before_timestamp: Union[Union[int, None], Omit] = omit,
        use_threads: Union[Union[bool, None], Omit] = omit,
        user_original_query: Union[Union[str, None], Omit] = omit,
        web_search_options: Union[
            Union["WebSearchOptionsInput", Mapping[str, object]], Omit
        ] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> CompletionResponseOutput: ...
    @overload
    def create(
        self,
        *,
        messages: Sequence[Union["ChatMessageInputInput", Mapping[str, object]]],
        model: str,
        _debug_pro_search: Union[bool, Omit] = omit,
        _force_new_agent: Union[Union[bool, None], Omit] = omit,
        _inputs: Union[Union[Sequence[int], None], Omit] = omit,
        _prompt_token_length: Union[Union[int, None], Omit] = omit,
        best_of: Union[Union[int, None], Omit] = omit,
        country: Union[Union[str, None], Omit] = omit,
        cum_logprobs: Union[Union[bool, None], Omit] = omit,
        disable_search: Union[Union[bool, None], Omit] = omit,
        diverse_first_token: Union[Union[bool, None], Omit] = omit,
        enable_search_classifier: Union[Union[bool, None], Omit] = omit,
        file_workspace_id: Union[Union[str, None], Omit] = omit,
        frequency_penalty: Union[Union[float, None], Omit] = omit,
        has_image_url: Union[bool, Omit] = omit,
        image_domain_filter: Union[Union[Sequence[str], None], Omit] = omit,
        image_format_filter: Union[Union[Sequence[str], None], Omit] = omit,
        language_preference: Union[Union[str, None], Omit] = omit,
        last_updated_after_filter: Union[Union[str, None], Omit] = omit,
        last_updated_before_filter: Union[Union[str, None], Omit] = omit,
        latitude: Union[Union[float, None], Omit] = omit,
        logprobs: Union[Union[bool, None], Omit] = omit,
        longitude: Union[Union[float, None], Omit] = omit,
        max_tokens: Union[Union[int, None], Omit] = omit,
        n: Union[Union[int, None], Omit] = omit,
        num_images: Union[int, Omit] = omit,
        num_search_results: Union[int, Omit] = omit,
        parallel_tool_calls: Union[Union[bool, None], Omit] = omit,
        presence_penalty: Union[Union[float, None], Omit] = omit,
        ranking_model: Union[Union[str, None], Omit] = omit,
        reasoning_effort: Union[
            Union[Literal["minimal", "low", "medium", "high"], None], Omit
        ] = omit,
        response_format: Union[
            Union[
                Union["ResponseFormatTextInput", Mapping[str, object]],
                Union["ResponseFormatJSONSchemaInput", Mapping[str, object]],
                Union["ResponseFormatRegexInput", Mapping[str, object]],
                None,
            ],
            Omit,
        ] = omit,
        response_formatting_locale: Union[Union[str, None], Omit] = omit,
        response_metadata: Union[Union[dict[str, Any], None], Omit] = omit,
        return_images: Union[Union[bool, None], Omit] = omit,
        return_related_questions: Union[Union[bool, None], Omit] = omit,
        safe_search: Union[Union[bool, None], Omit] = omit,
        search_after_date_filter: Union[Union[str, None], Omit] = omit,
        search_before_date_filter: Union[Union[str, None], Omit] = omit,
        search_domain_filter: Union[Union[Sequence[str], None], Omit] = omit,
        search_internal_properties: Union[Union[dict[str, Any], None], Omit] = omit,
        search_language_filter: Union[Union[Sequence[str], None], Omit] = omit,
        search_mode: Union[Union[Literal["web", "academic", "sec"], None], Omit] = omit,
        search_recency_filter: Union[
            Union[Literal["hour", "day", "week", "month", "year"], None], Omit
        ] = omit,
        search_tenant: Union[Union[str, None], Omit] = omit,
        stop: Union[Union[str, Sequence[str], None], Omit] = omit,
        stream: Literal[True],
        stream_mode: Union[Literal["full", "concise"], Omit] = omit,
        temperature: Union[Union[float, None], Omit] = omit,
        thread_id: Union[Union[str, None], Omit] = omit,
        tool_choice: Union[
            Union[Literal["none", "auto", "required"], None], Omit
        ] = omit,
        tools: Union[
            Union[Sequence[Union["ToolSpecInput", Mapping[str, object]]], None], Omit
        ] = omit,
        top_k: Union[Union[int, None], Omit] = omit,
        top_logprobs: Union[Union[int, None], Omit] = omit,
        top_p: Union[Union[float, None], Omit] = omit,
        updated_after_timestamp: Union[Union[int, None], Omit] = omit,
        updated_before_timestamp: Union[Union[int, None], Omit] = omit,
        use_threads: Union[Union[bool, None], Omit] = omit,
        user_original_query: Union[Union[str, None], Omit] = omit,
        web_search_options: Union[
            Union["WebSearchOptionsInput", Mapping[str, object]], Omit
        ] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> Stream["CompletionResponseOutput"]: ...
    def create(
        self,
        *,
        messages: Sequence[Union["ChatMessageInputInput", Mapping[str, object]]],
        model: str,
        _debug_pro_search: Union[bool, Omit] = omit,
        _force_new_agent: Union[Union[bool, None], Omit] = omit,
        _inputs: Union[Union[Sequence[int], None], Omit] = omit,
        _prompt_token_length: Union[Union[int, None], Omit] = omit,
        best_of: Union[Union[int, None], Omit] = omit,
        country: Union[Union[str, None], Omit] = omit,
        cum_logprobs: Union[Union[bool, None], Omit] = omit,
        disable_search: Union[Union[bool, None], Omit] = omit,
        diverse_first_token: Union[Union[bool, None], Omit] = omit,
        enable_search_classifier: Union[Union[bool, None], Omit] = omit,
        file_workspace_id: Union[Union[str, None], Omit] = omit,
        frequency_penalty: Union[Union[float, None], Omit] = omit,
        has_image_url: Union[bool, Omit] = omit,
        image_domain_filter: Union[Union[Sequence[str], None], Omit] = omit,
        image_format_filter: Union[Union[Sequence[str], None], Omit] = omit,
        language_preference: Union[Union[str, None], Omit] = omit,
        last_updated_after_filter: Union[Union[str, None], Omit] = omit,
        last_updated_before_filter: Union[Union[str, None], Omit] = omit,
        latitude: Union[Union[float, None], Omit] = omit,
        logprobs: Union[Union[bool, None], Omit] = omit,
        longitude: Union[Union[float, None], Omit] = omit,
        max_tokens: Union[Union[int, None], Omit] = omit,
        n: Union[Union[int, None], Omit] = omit,
        num_images: Union[int, Omit] = omit,
        num_search_results: Union[int, Omit] = omit,
        parallel_tool_calls: Union[Union[bool, None], Omit] = omit,
        presence_penalty: Union[Union[float, None], Omit] = omit,
        ranking_model: Union[Union[str, None], Omit] = omit,
        reasoning_effort: Union[
            Union[Literal["minimal", "low", "medium", "high"], None], Omit
        ] = omit,
        response_format: Union[
            Union[
                Union["ResponseFormatTextInput", Mapping[str, object]],
                Union["ResponseFormatJSONSchemaInput", Mapping[str, object]],
                Union["ResponseFormatRegexInput", Mapping[str, object]],
                None,
            ],
            Omit,
        ] = omit,
        response_formatting_locale: Union[Union[str, None], Omit] = omit,
        response_metadata: Union[Union[dict[str, Any], None], Omit] = omit,
        return_images: Union[Union[bool, None], Omit] = omit,
        return_related_questions: Union[Union[bool, None], Omit] = omit,
        safe_search: Union[Union[bool, None], Omit] = omit,
        search_after_date_filter: Union[Union[str, None], Omit] = omit,
        search_before_date_filter: Union[Union[str, None], Omit] = omit,
        search_domain_filter: Union[Union[Sequence[str], None], Omit] = omit,
        search_internal_properties: Union[Union[dict[str, Any], None], Omit] = omit,
        search_language_filter: Union[Union[Sequence[str], None], Omit] = omit,
        search_mode: Union[Union[Literal["web", "academic", "sec"], None], Omit] = omit,
        search_recency_filter: Union[
            Union[Literal["hour", "day", "week", "month", "year"], None], Omit
        ] = omit,
        search_tenant: Union[Union[str, None], Omit] = omit,
        stop: Union[Union[str, Sequence[str], None], Omit] = omit,
        stream: Union[Union[bool, None], Omit] = omit,
        stream_mode: Union[Literal["full", "concise"], Omit] = omit,
        temperature: Union[Union[float, None], Omit] = omit,
        thread_id: Union[Union[str, None], Omit] = omit,
        tool_choice: Union[
            Union[Literal["none", "auto", "required"], None], Omit
        ] = omit,
        tools: Union[
            Union[Sequence[Union["ToolSpecInput", Mapping[str, object]]], None], Omit
        ] = omit,
        top_k: Union[Union[int, None], Omit] = omit,
        top_logprobs: Union[Union[int, None], Omit] = omit,
        top_p: Union[Union[float, None], Omit] = omit,
        updated_after_timestamp: Union[Union[int, None], Omit] = omit,
        updated_before_timestamp: Union[Union[int, None], Omit] = omit,
        use_threads: Union[Union[bool, None], Omit] = omit,
        user_original_query: Union[Union[str, None], Omit] = omit,
        web_search_options: Union[
            Union["WebSearchOptionsInput", Mapping[str, object]], Omit
        ] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> Union["CompletionResponseOutput", Stream["CompletionResponseOutput"]]:
        _body = ApiChatCompletionsRequestInput.model_validate(
            _without_omitted(
                {
                    "_debug_pro_search": _debug_pro_search,
                    "_force_new_agent": _force_new_agent,
                    "_inputs": _inputs,
                    "_prompt_token_length": _prompt_token_length,
                    "best_of": best_of,
                    "country": country,
                    "cum_logprobs": cum_logprobs,
                    "disable_search": disable_search,
                    "diverse_first_token": diverse_first_token,
                    "enable_search_classifier": enable_search_classifier,
                    "file_workspace_id": file_workspace_id,
                    "frequency_penalty": frequency_penalty,
                    "has_image_url": has_image_url,
                    "image_domain_filter": image_domain_filter,
                    "image_format_filter": image_format_filter,
                    "language_preference": language_preference,
                    "last_updated_after_filter": last_updated_after_filter,
                    "last_updated_before_filter": last_updated_before_filter,
                    "latitude": latitude,
                    "logprobs": logprobs,
                    "longitude": longitude,
                    "max_tokens": max_tokens,
                    "messages": messages,
                    "model": model,
                    "n": n,
                    "num_images": num_images,
                    "num_search_results": num_search_results,
                    "parallel_tool_calls": parallel_tool_calls,
                    "presence_penalty": presence_penalty,
                    "ranking_model": ranking_model,
                    "reasoning_effort": reasoning_effort,
                    "response_format": response_format,
                    "response_formatting_locale": response_formatting_locale,
                    "response_metadata": response_metadata,
                    "return_images": return_images,
                    "return_related_questions": return_related_questions,
                    "safe_search": safe_search,
                    "search_after_date_filter": search_after_date_filter,
                    "search_before_date_filter": search_before_date_filter,
                    "search_domain_filter": search_domain_filter,
                    "search_internal_properties": search_internal_properties,
                    "search_language_filter": search_language_filter,
                    "search_mode": search_mode,
                    "search_recency_filter": search_recency_filter,
                    "search_tenant": search_tenant,
                    "stop": stop,
                    "stream": stream,
                    "stream_mode": stream_mode,
                    "temperature": temperature,
                    "thread_id": thread_id,
                    "tool_choice": tool_choice,
                    "tools": tools,
                    "top_k": top_k,
                    "top_logprobs": top_logprobs,
                    "top_p": top_p,
                    "updated_after_timestamp": updated_after_timestamp,
                    "updated_before_timestamp": updated_before_timestamp,
                    "use_threads": use_threads,
                    "user_original_query": user_original_query,
                    "web_search_options": web_search_options,
                }
            )
        )
        _body_data = _body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            Union["CompletionResponseOutput", Stream["CompletionResponseOutput"]],
            self._post(
                "/chat/completions",
                cast_to=CompletionResponseOutput,
                body=_body_data,
                stream=stream is True,
                stream_cls=Stream["CompletionResponseOutput"],
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class MonitorsRunsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> MonitorsRunsResourceWithRawResponse:
        return MonitorsRunsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> MonitorsRunsResourceWithStreamingResponse:
        return MonitorsRunsResourceWithStreamingResponse(self)

    def list(
        self,
        monitor_id: str,
        *,
        after: Union[str, Omit] = omit,
        limit: Union[int, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "MonitorRunListOutput":
        if monitor_id is None or (
            isinstance(monitor_id, str) and not str.__str__(monitor_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `monitor_id` but received "
                + repr(monitor_id)
            )
        _query_parameters = _without_omitted({"after": after, "limit": limit})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "MonitorRunListOutput",
            self._get(
                "/v1/monitors/{monitor_id}/runs".format(
                    monitor_id=_path_segment(monitor_id)
                ),
                cast_to=MonitorRunListOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    def retrieve(
        self,
        run_id: str,
        *,
        monitor_id: str,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "MonitorRunOutput":
        if monitor_id is None or (
            isinstance(monitor_id, str) and not str.__str__(monitor_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `monitor_id` but received "
                + repr(monitor_id)
            )
        if run_id is None or (isinstance(run_id, str) and not str.__str__(run_id)):
            raise ValueError(
                "Expected a non-empty value for `run_id` but received " + repr(run_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "MonitorRunOutput",
            self._get(
                "/v1/monitors/{monitor_id}/runs/{run_id}".format(
                    monitor_id=_path_segment(monitor_id), run_id=_path_segment(run_id)
                ),
                cast_to=MonitorRunOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class MonitorsWebhookResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> MonitorsWebhookResourceWithRawResponse:
        return MonitorsWebhookResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> MonitorsWebhookResourceWithStreamingResponse:
        return MonitorsWebhookResourceWithStreamingResponse(self)

    def test(
        self,
        monitor_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "MonitorWebhookTestOutput":
        if monitor_id is None or (
            isinstance(monitor_id, str) and not str.__str__(monitor_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `monitor_id` but received "
                + repr(monitor_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "MonitorWebhookTestOutput",
            self._post(
                "/v1/monitors/{monitor_id}/webhook/test".format(
                    monitor_id=_path_segment(monitor_id)
                ),
                cast_to=MonitorWebhookTestOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class ResponsesFilesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ResponsesFilesResourceWithRawResponse:
        return ResponsesFilesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ResponsesFilesResourceWithStreamingResponse:
        return ResponsesFilesResourceWithStreamingResponse(self)

    def content(
        self,
        file_id: str,
        *,
        response_id: str,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> BinaryAPIResponse:
        if file_id is None or (isinstance(file_id, str) and not str.__str__(file_id)):
            raise ValueError(
                "Expected a non-empty value for `file_id` but received " + repr(file_id)
            )
        if response_id is None or (
            isinstance(response_id, str) and not str.__str__(response_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `response_id` but received "
                + repr(response_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers(
            {"Accept": "application/octet-stream"}
        )
        _result = cast(
            BinaryAPIResponse,
            self._get(
                "/v1/responses/{response_id}/files/{file_id}/content".format(
                    file_id=_path_segment(file_id),
                    response_id=_path_segment(response_id),
                ),
                cast_to=BinaryAPIResponse,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    def list(
        self,
        response_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "ResponseFileListOutput":
        if response_id is None or (
            isinstance(response_id, str) and not str.__str__(response_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `response_id` but received "
                + repr(response_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "ResponseFileListOutput",
            self._get(
                "/v1/responses/{response_id}/files".format(
                    response_id=_path_segment(response_id)
                ),
                cast_to=ResponseFileListOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class SkillsRevisionsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> SkillsRevisionsResourceWithRawResponse:
        return SkillsRevisionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SkillsRevisionsResourceWithStreamingResponse:
        return SkillsRevisionsResourceWithStreamingResponse(self)

    def list(
        self,
        skill_id: str,
        *,
        limit: Union[int, Omit] = omit,
        page_token: Union[str, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "SkillRevisionListOutput":
        if skill_id is None or (
            isinstance(skill_id, str) and not str.__str__(skill_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `skill_id` but received "
                + repr(skill_id)
            )
        _query_parameters = _without_omitted({"limit": limit, "page_token": page_token})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "SkillRevisionListOutput",
            self._get(
                "/v1/skills/{skill_id}/revisions".format(
                    skill_id=_path_segment(skill_id)
                ),
                cast_to=SkillRevisionListOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class AsyncResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncResourceWithRawResponse:
        return AsyncResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncResourceWithStreamingResponse:
        return AsyncResourceWithStreamingResponse(self)

    @cached_property
    def chat(self) -> AsyncChatResource:
        return AsyncChatResource(self._client)


class BatchesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> BatchesResourceWithRawResponse:
        return BatchesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> BatchesResourceWithStreamingResponse:
        return BatchesResourceWithStreamingResponse(self)

    def cancel(
        self,
        batch_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "BatchOutput":
        if batch_id is None or (
            isinstance(batch_id, str) and not str.__str__(batch_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `batch_id` but received "
                + repr(batch_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "BatchOutput",
            self._post(
                "/v1/batches/{batch_id}/cancel".format(
                    batch_id=_path_segment(batch_id)
                ),
                cast_to=BatchOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    def create(
        self,
        *,
        endpoint: Literal["/v1/responses"],
        input_file_id: str,
        idempotency_key: Union[str, Omit] = omit,
        completion_window: Union[Literal["24h"], Omit] = omit,
        metadata: Union[Union[dict[str, str], None], Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "BatchOutput":
        _body = BatchCreateRequestInput.model_validate(
            _without_omitted(
                {
                    "completion_window": completion_window,
                    "endpoint": endpoint,
                    "input_file_id": input_file_id,
                    "metadata": metadata,
                }
            )
        )
        _body_data = _body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers(
            {"Idempotency-Key": idempotency_key}
        )
        _result = cast(
            "BatchOutput",
            self._post(
                "/v1/batches",
                cast_to=BatchOutput,
                body=_body_data,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    def list(
        self,
        *,
        after: Union[str, Omit] = omit,
        limit: Union[int, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "BatchListOutput":
        _query_parameters = _without_omitted({"after": after, "limit": limit})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "BatchListOutput",
            self._get(
                "/v1/batches",
                cast_to=BatchListOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    def retrieve(
        self,
        batch_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "BatchOutput":
        if batch_id is None or (
            isinstance(batch_id, str) and not str.__str__(batch_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `batch_id` but received "
                + repr(batch_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "BatchOutput",
            self._get(
                "/v1/batches/{batch_id}".format(batch_id=_path_segment(batch_id)),
                cast_to=BatchOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class BrowserResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> BrowserResourceWithRawResponse:
        return BrowserResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> BrowserResourceWithStreamingResponse:
        return BrowserResourceWithStreamingResponse(self)

    @cached_property
    def sessions(self) -> BrowserSessionsResource:
        return BrowserSessionsResource(self._client)


class ChatResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ChatResourceWithRawResponse:
        return ChatResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ChatResourceWithStreamingResponse:
        return ChatResourceWithStreamingResponse(self)

    @cached_property
    def completions(self) -> ChatCompletionsResource:
        return ChatCompletionsResource(self._client)


class ContextResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ContextResourceWithRawResponse:
        return ContextResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ContextResourceWithStreamingResponse:
        return ContextResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        urls: Sequence[str],
        cache_only: Union[bool, Omit] = omit,
        formats: Union[
            Sequence[Literal["markdown", "html", "links", "highlights"]], Omit
        ] = omit,
        highlights: Union[
            Union["ContextHighlightsInput", Mapping[str, object]], Omit
        ] = omit,
        if_modified_since: Union[str, Omit] = omit,
        markdown: Union[
            Union["ContextMarkdownOptionsInput", Mapping[str, object]], Omit
        ] = omit,
        max_age_seconds: Union[int, Omit] = omit,
        snapshot_as_of: Union[datetime, Omit] = omit,
        timeout_ms: Union[int, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "ContextResponseOutput":
        _body = ContextRequestInput.model_validate(
            _without_omitted(
                {
                    "cache_only": cache_only,
                    "formats": formats,
                    "highlights": highlights,
                    "if_modified_since": if_modified_since,
                    "markdown": markdown,
                    "max_age_seconds": max_age_seconds,
                    "snapshot_as_of": snapshot_as_of,
                    "timeout_ms": timeout_ms,
                    "urls": urls,
                }
            )
        )
        _body_data = _body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "ContextResponseOutput",
            self._post(
                "/v1/context",
                cast_to=ContextResponseOutput,
                body=_body_data,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class ContextualizedEmbeddingsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ContextualizedEmbeddingsResourceWithRawResponse:
        return ContextualizedEmbeddingsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(
        self,
    ) -> ContextualizedEmbeddingsResourceWithStreamingResponse:
        return ContextualizedEmbeddingsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        input: Sequence[Sequence[str]],
        model: Literal["pplx-embed-context-v1-0.6b", "pplx-embed-context-v1-4b"],
        dimensions: Union[int, Omit] = omit,
        encoding_format: Union[Literal["base64_int8", "base64_binary"], Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "ContextualizedEmbeddingsResponseOutput":
        _body = ContextualizedEmbeddingsRequestInput.model_validate(
            _without_omitted(
                {
                    "dimensions": dimensions,
                    "encoding_format": encoding_format,
                    "input": input,
                    "model": model,
                }
            )
        )
        _body_data = _body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "ContextualizedEmbeddingsResponseOutput",
            self._post(
                "/v1/contextualizedembeddings",
                cast_to=ContextualizedEmbeddingsResponseOutput,
                body=_body_data,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class DecisionsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> DecisionsResourceWithRawResponse:
        return DecisionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> DecisionsResourceWithStreamingResponse:
        return DecisionsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        model: str,
        questions: Mapping[str, Union["DecisionQuestionInput", Mapping[str, object]]],
        state: Union[str, dict[str, Any], Sequence[Any]],
        max_staleness: Union[int, Omit] = omit,
        mode: Union[Literal["web_grounding"], Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "DecisionsResponseOutput":
        _body = DecisionsRequestInput.model_validate(
            _without_omitted(
                {
                    "max_staleness": max_staleness,
                    "mode": mode,
                    "model": model,
                    "questions": questions,
                    "state": state,
                }
            )
        )
        _body_data = _body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "DecisionsResponseOutput",
            self._post(
                "/v1/decisions",
                cast_to=DecisionsResponseOutput,
                body=_body_data,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class EmbeddingsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> EmbeddingsResourceWithRawResponse:
        return EmbeddingsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> EmbeddingsResourceWithStreamingResponse:
        return EmbeddingsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        input: Union[
            str,
            Sequence[str],
            Sequence[Sequence[str]],
            Sequence[
                Union["EmbeddingsRequestInputVariant4ItemInput", Mapping[str, object]]
            ],
        ],
        model: Literal[
            "pplx-embed-v1-0.6b",
            "pplx-embed-v1-4b",
            "pplx-embed-v2-context-9b",
            "pplx-embed-v2-context-0.6b",
        ],
        dimensions: Union[int, Omit] = omit,
        encoding_format: Union[Literal["base64_int8", "base64_binary"], Omit] = omit,
        input_type: Union[Literal["query", "document"], Omit] = omit,
        num_chunks: Union[Literal[1, 2, 4, 8, 16, 32], Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "EmbeddingsResponseOutput":
        _body = EmbeddingsRequestInput.model_validate(
            _without_omitted(
                {
                    "dimensions": dimensions,
                    "encoding_format": encoding_format,
                    "input": input,
                    "input_type": input_type,
                    "model": model,
                    "num_chunks": num_chunks,
                }
            )
        )
        _body_data = _body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "EmbeddingsResponseOutput",
            self._post(
                "/v1/embeddings",
                cast_to=EmbeddingsResponseOutput,
                body=_body_data,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class FilesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> FilesResourceWithRawResponse:
        return FilesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> FilesResourceWithStreamingResponse:
        return FilesResourceWithStreamingResponse(self)

    def content(
        self,
        file_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> BinaryAPIResponse:
        if file_id is None or (isinstance(file_id, str) and not str.__str__(file_id)):
            raise ValueError(
                "Expected a non-empty value for `file_id` but received " + repr(file_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers(
            {"Accept": "application/octet-stream"}
        )
        _result = cast(
            BinaryAPIResponse,
            self._get(
                "/v1/files/{file_id}/content".format(file_id=_path_segment(file_id)),
                cast_to=BinaryAPIResponse,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    def create(
        self,
        *,
        file: FileInput,
        purpose: Literal["batch"],
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "FileObjectOutput":
        _body = FileUploadInput.model_validate(
            _without_omitted({"file": file, "purpose": purpose})
        )
        _body_data = _body.model_dump(mode="python", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers(
            {
                "Content-Type": "multipart/form-data",
            }
        )
        _result = cast(
            "FileObjectOutput",
            self._post(
                "/v1/files",
                cast_to=FileObjectOutput,
                files={
                    _k: _v for _k, _v in _body_data.items() if _k not in ("purpose",)
                },
                body={_k: _v for _k, _v in _body_data.items() if _k in ("purpose",)},
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    def delete(
        self,
        file_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "FileDeletedOutput":
        if file_id is None or (isinstance(file_id, str) and not str.__str__(file_id)):
            raise ValueError(
                "Expected a non-empty value for `file_id` but received " + repr(file_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "FileDeletedOutput",
            self._delete(
                "/v1/files/{file_id}".format(file_id=_path_segment(file_id)),
                cast_to=FileDeletedOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    def list(
        self,
        *,
        after: Union[str, Omit] = omit,
        limit: Union[int, Omit] = omit,
        order: Union[Literal["asc", "desc"], Omit] = omit,
        purpose: Union["FilePurposeInput", Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "FileObjectListOutput":
        _query_parameters = _without_omitted(
            {"after": after, "limit": limit, "order": order, "purpose": purpose}
        )
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "FileObjectListOutput",
            self._get(
                "/v1/files",
                cast_to=FileObjectListOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    def retrieve(
        self,
        file_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "FileObjectOutput":
        if file_id is None or (isinstance(file_id, str) and not str.__str__(file_id)):
            raise ValueError(
                "Expected a non-empty value for `file_id` but received " + repr(file_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "FileObjectOutput",
            self._get(
                "/v1/files/{file_id}".format(file_id=_path_segment(file_id)),
                cast_to=FileObjectOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class ModelsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ModelsResourceWithRawResponse:
        return ModelsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ModelsResourceWithStreamingResponse:
        return ModelsResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "ModelListOutput":
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "ModelListOutput",
            self._get(
                "/v1/models",
                cast_to=ModelListOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class MonitorsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> MonitorsResourceWithRawResponse:
        return MonitorsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> MonitorsResourceWithStreamingResponse:
        return MonitorsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        name: str,
        schedule: Union["MonitorScheduleRequestInput", Mapping[str, object]],
        targets: "MonitorTargetsInput",
        idempotency_key: Union[str, Omit] = omit,
        allow_backfill: Union[bool, Omit] = omit,
        goal: Union[str, Omit] = omit,
        metadata: Union[
            Union["MonitorMetadataInput", Mapping[str, object]], Omit
        ] = omit,
        webhook: Union[Union["MonitorWebhookRequestInput", None], Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "MonitorOutput":
        _body = CreateMonitorRequestInput.model_validate(
            _without_omitted(
                {
                    "allow_backfill": allow_backfill,
                    "goal": goal,
                    "metadata": metadata,
                    "name": name,
                    "schedule": schedule,
                    "targets": targets,
                    "webhook": webhook,
                }
            )
        )
        _body_data = _body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers(
            {"Idempotency-Key": idempotency_key}
        )
        _result = cast(
            "MonitorOutput",
            self._post(
                "/v1/monitors",
                cast_to=MonitorOutput,
                body=_body_data,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    def delete(
        self,
        monitor_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "DeleteMonitorResponseOutput":
        if monitor_id is None or (
            isinstance(monitor_id, str) and not str.__str__(monitor_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `monitor_id` but received "
                + repr(monitor_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "DeleteMonitorResponseOutput",
            self._delete(
                "/v1/monitors/{monitor_id}".format(
                    monitor_id=_path_segment(monitor_id)
                ),
                cast_to=DeleteMonitorResponseOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    def list(
        self,
        *,
        after: Union[str, Omit] = omit,
        limit: Union[int, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "MonitorListOutput":
        _query_parameters = _without_omitted({"after": after, "limit": limit})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "MonitorListOutput",
            self._get(
                "/v1/monitors",
                cast_to=MonitorListOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    def pause(
        self,
        monitor_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "MonitorOutput":
        if monitor_id is None or (
            isinstance(monitor_id, str) and not str.__str__(monitor_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `monitor_id` but received "
                + repr(monitor_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "MonitorOutput",
            self._post(
                "/v1/monitors/{monitor_id}/pause".format(
                    monitor_id=_path_segment(monitor_id)
                ),
                cast_to=MonitorOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    def resume(
        self,
        monitor_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "MonitorOutput":
        if monitor_id is None or (
            isinstance(monitor_id, str) and not str.__str__(monitor_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `monitor_id` but received "
                + repr(monitor_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "MonitorOutput",
            self._post(
                "/v1/monitors/{monitor_id}/resume".format(
                    monitor_id=_path_segment(monitor_id)
                ),
                cast_to=MonitorOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    def retrieve(
        self,
        monitor_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "MonitorOutput":
        if monitor_id is None or (
            isinstance(monitor_id, str) and not str.__str__(monitor_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `monitor_id` but received "
                + repr(monitor_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "MonitorOutput",
            self._get(
                "/v1/monitors/{monitor_id}".format(
                    monitor_id=_path_segment(monitor_id)
                ),
                cast_to=MonitorOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    def run(
        self,
        monitor_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "MonitorRunOutput":
        if monitor_id is None or (
            isinstance(monitor_id, str) and not str.__str__(monitor_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `monitor_id` but received "
                + repr(monitor_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "MonitorRunOutput",
            self._post(
                "/v1/monitors/{monitor_id}/run".format(
                    monitor_id=_path_segment(monitor_id)
                ),
                cast_to=MonitorRunOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    def update(
        self,
        monitor_id: str,
        *,
        goal: Union[Union[str, None], Omit] = omit,
        metadata: Union[Union[dict[str, str], None], Omit] = omit,
        name: Union[str, Omit] = omit,
        schedule: Union[
            Union["MonitorScheduleRequestInput", Mapping[str, object]], Omit
        ] = omit,
        targets: Union["MonitorTargetsInput", Omit] = omit,
        webhook: Union[Union["MonitorWebhookRequestInput", None], Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "MonitorOutput":
        if monitor_id is None or (
            isinstance(monitor_id, str) and not str.__str__(monitor_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `monitor_id` but received "
                + repr(monitor_id)
            )
        _body = UpdateMonitorRequestInput.model_validate(
            _without_omitted(
                {
                    "goal": goal,
                    "metadata": metadata,
                    "name": name,
                    "schedule": schedule,
                    "targets": targets,
                    "webhook": webhook,
                }
            )
        )
        _body_data = _body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "MonitorOutput",
            self._patch(
                "/v1/monitors/{monitor_id}".format(
                    monitor_id=_path_segment(monitor_id)
                ),
                cast_to=MonitorOutput,
                body=_body_data,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    @cached_property
    def runs(self) -> MonitorsRunsResource:
        return MonitorsRunsResource(self._client)

    @cached_property
    def webhook(self) -> MonitorsWebhookResource:
        return MonitorsWebhookResource(self._client)


class ResponsesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ResponsesResourceWithRawResponse:
        return ResponsesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ResponsesResourceWithStreamingResponse:
        return ResponsesResourceWithStreamingResponse(self)

    def cancel(
        self,
        response_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "ResponsesCancelResponseOutput":
        if response_id is None or (
            isinstance(response_id, str) and not str.__str__(response_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `response_id` but received "
                + repr(response_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "ResponsesCancelResponseOutput",
            self._post(
                "/v1/responses/{response_id}/cancel".format(
                    response_id=_path_segment(response_id)
                ),
                cast_to=ResponsesCancelResponseOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    @overload
    def create(
        self,
        *,
        input: "InputInput",
        background: Union[Union[bool, None], Omit] = omit,
        effort: Union[str, Omit] = omit,
        instructions: Union[str, Omit] = omit,
        language_preference: Union[str, Omit] = omit,
        max_output_tokens: Union[int, Omit] = omit,
        max_steps: Union[int, Omit] = omit,
        model: Union[str, Omit] = omit,
        models: Union[Sequence[str], Omit] = omit,
        preset: Union[str, Omit] = omit,
        previous_response_id: Union[str, Omit] = omit,
        profile: Union["ProfileReferenceInput", Omit] = omit,
        prompt_cache_key: Union[str, Omit] = omit,
        prompt_cache_options: Union[
            Union["PromptCacheOptionsInput", Mapping[str, object]], Omit
        ] = omit,
        reasoning: Union[
            Union["ReasoningConfigInput", Mapping[str, object]], Omit
        ] = omit,
        response_format: Union[
            Union["ResponseFormatInput", Mapping[str, object]], Omit
        ] = omit,
        service_tier: Union[
            Literal["auto", "default", "flex", "priority", "fast"], Omit
        ] = omit,
        skills: Union[Sequence[Union["SkillInput", Mapping[str, object]]], Omit] = omit,
        step_budget_reminder: Union[bool, Omit] = omit,
        store: Union[bool, Omit] = omit,
        stream: Union[Literal[False], Omit] = omit,
        temperature: Union[float, Omit] = omit,
        tool_choice: Union["ToolChoiceInput", Omit] = omit,
        tools: Union[Sequence[Union["ToolInput", Mapping[str, object]]], Omit] = omit,
        top_p: Union[float, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> ResponsesResponseOutput: ...
    @overload
    def create(
        self,
        *,
        input: "InputInput",
        background: Union[Union[bool, None], Omit] = omit,
        effort: Union[str, Omit] = omit,
        instructions: Union[str, Omit] = omit,
        language_preference: Union[str, Omit] = omit,
        max_output_tokens: Union[int, Omit] = omit,
        max_steps: Union[int, Omit] = omit,
        model: Union[str, Omit] = omit,
        models: Union[Sequence[str], Omit] = omit,
        preset: Union[str, Omit] = omit,
        previous_response_id: Union[str, Omit] = omit,
        profile: Union["ProfileReferenceInput", Omit] = omit,
        prompt_cache_key: Union[str, Omit] = omit,
        prompt_cache_options: Union[
            Union["PromptCacheOptionsInput", Mapping[str, object]], Omit
        ] = omit,
        reasoning: Union[
            Union["ReasoningConfigInput", Mapping[str, object]], Omit
        ] = omit,
        response_format: Union[
            Union["ResponseFormatInput", Mapping[str, object]], Omit
        ] = omit,
        service_tier: Union[
            Literal["auto", "default", "flex", "priority", "fast"], Omit
        ] = omit,
        skills: Union[Sequence[Union["SkillInput", Mapping[str, object]]], Omit] = omit,
        step_budget_reminder: Union[bool, Omit] = omit,
        store: Union[bool, Omit] = omit,
        stream: Literal[True],
        temperature: Union[float, Omit] = omit,
        tool_choice: Union["ToolChoiceInput", Omit] = omit,
        tools: Union[Sequence[Union["ToolInput", Mapping[str, object]]], Omit] = omit,
        top_p: Union[float, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> Stream["ResponseStreamEventOutput"]: ...
    def create(
        self,
        *,
        input: "InputInput",
        background: Union[Union[bool, None], Omit] = omit,
        effort: Union[str, Omit] = omit,
        instructions: Union[str, Omit] = omit,
        language_preference: Union[str, Omit] = omit,
        max_output_tokens: Union[int, Omit] = omit,
        max_steps: Union[int, Omit] = omit,
        model: Union[str, Omit] = omit,
        models: Union[Sequence[str], Omit] = omit,
        preset: Union[str, Omit] = omit,
        previous_response_id: Union[str, Omit] = omit,
        profile: Union["ProfileReferenceInput", Omit] = omit,
        prompt_cache_key: Union[str, Omit] = omit,
        prompt_cache_options: Union[
            Union["PromptCacheOptionsInput", Mapping[str, object]], Omit
        ] = omit,
        reasoning: Union[
            Union["ReasoningConfigInput", Mapping[str, object]], Omit
        ] = omit,
        response_format: Union[
            Union["ResponseFormatInput", Mapping[str, object]], Omit
        ] = omit,
        service_tier: Union[
            Literal["auto", "default", "flex", "priority", "fast"], Omit
        ] = omit,
        skills: Union[Sequence[Union["SkillInput", Mapping[str, object]]], Omit] = omit,
        step_budget_reminder: Union[bool, Omit] = omit,
        store: Union[bool, Omit] = omit,
        stream: Union[bool, Omit] = omit,
        temperature: Union[float, Omit] = omit,
        tool_choice: Union["ToolChoiceInput", Omit] = omit,
        tools: Union[Sequence[Union["ToolInput", Mapping[str, object]]], Omit] = omit,
        top_p: Union[float, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> Union["ResponsesResponseOutput", Stream["ResponseStreamEventOutput"]]:
        "Deprecated parameters:\npreset: Use effort instead. If both are supplied, effort takes precedence when non-null."
        _body = ResponsesRequestInput.model_validate(
            _without_omitted(
                {
                    "background": background,
                    "effort": effort,
                    "input": input,
                    "instructions": instructions,
                    "language_preference": language_preference,
                    "max_output_tokens": max_output_tokens,
                    "max_steps": max_steps,
                    "model": model,
                    "models": models,
                    "preset": preset,
                    "previous_response_id": previous_response_id,
                    "profile": profile,
                    "prompt_cache_key": prompt_cache_key,
                    "prompt_cache_options": prompt_cache_options,
                    "reasoning": reasoning,
                    "response_format": response_format,
                    "service_tier": service_tier,
                    "skills": skills,
                    "step_budget_reminder": step_budget_reminder,
                    "store": store,
                    "stream": stream,
                    "temperature": temperature,
                    "tool_choice": tool_choice,
                    "tools": tools,
                    "top_p": top_p,
                }
            )
        )
        _body_data = _body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            Union["ResponsesResponseOutput", Stream["ResponseStreamEventOutput"]],
            self._post(
                "/v1/responses",
                cast_to=ResponsesResponseOutput,
                body=_body_data,
                stream=stream is True,
                stream_cls=Stream["ResponseStreamEventOutput"],
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    @overload
    def retrieve(
        self,
        response_id: str,
        *,
        format: Union[Literal["default", "short"], Omit] = omit,
        starting_after: Union[int, Omit] = omit,
        stream: Union[Literal[False], Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> ResponsesResponseOutput: ...
    @overload
    def retrieve(
        self,
        response_id: str,
        *,
        format: Union[Literal["default", "short"], Omit] = omit,
        starting_after: int,
        stream: Literal[True],
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> Stream["ResponseStreamEventOutput"]: ...
    @overload
    def retrieve(
        self,
        response_id: str,
        *,
        format: Union[Literal["default", "short"], Omit] = omit,
        starting_after: int,
        stream: bool,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> Union["ResponsesResponseOutput", Stream["ResponseStreamEventOutput"]]: ...
    def retrieve(
        self,
        response_id: str,
        *,
        format: Union[Literal["default", "short"], Omit] = omit,
        starting_after: Union[int, Omit] = omit,
        stream: Union[bool, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> Union["ResponsesResponseOutput", Stream["ResponseStreamEventOutput"]]:
        if response_id is None or (
            isinstance(response_id, str) and not str.__str__(response_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `response_id` but received "
                + repr(response_id)
            )
        if cast(object, stream) is None:
            stream = omit
        if (
            stream is not omit
            and cast(object, stream) is not True
            and cast(object, stream) is not False
        ):
            raise TypeError("stream must be a bool")
        _extra_query: dict[str, object] = {}
        for _key, _value in (extra_query or {}).items():
            if type(_key) is not str:
                raise TypeError("extra_query keys must be str")
            if _key not in ("format", "starting_after", "stream"):
                _extra_query[_key] = _value
        if starting_after is not omit and cast(object, starting_after) is not None:
            if (
                not isinstance(starting_after, int)
                or isinstance(starting_after, bool)
                or not 0 <= int.__index__(starting_after) <= 9007199254740991
            ):
                raise TypeError("starting_after must be a non-negative integer")
            starting_after = int.__index__(starting_after)
        if stream is True and (
            starting_after is omit or cast(object, starting_after) is None
        ):
            raise TypeError("stream=True requires starting_after")
        _query_parameters = _without_omitted(
            {"format": format, "starting_after": starting_after, "stream": stream}
        )
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            Union["ResponsesResponseOutput", Stream["ResponseStreamEventOutput"]],
            self._get(
                "/v1/responses/{response_id}".format(
                    response_id=_path_segment(response_id)
                ),
                cast_to=ResponsesResponseOutput,
                stream=stream is True,
                stream_cls=Stream["ResponseStreamEventOutput"],
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={
                        **_extra_query,
                        **{
                            key: value
                            for key, value in _query_parameters.items()
                            if value is not None
                        },
                    },
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    @cached_property
    def files(self) -> ResponsesFilesResource:
        return ResponsesFilesResource(self._client)


class SearchResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> SearchResourceWithRawResponse:
        return SearchResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SearchResourceWithStreamingResponse:
        return SearchResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        query: Union[str, Sequence[str]],
        country: Union[Union[str, None], Omit] = omit,
        display_server_time: Union[bool, Omit] = omit,
        last_updated_after_filter: Union[Union[str, None], Omit] = omit,
        last_updated_before_filter: Union[Union[str, None], Omit] = omit,
        latitude: Union[float, Omit] = omit,
        longitude: Union[float, Omit] = omit,
        max_results: Union[int, Omit] = omit,
        max_tokens: Union[int, Omit] = omit,
        max_tokens_per_page: Union[int, Omit] = omit,
        search_after_date_filter: Union[Union[str, None], Omit] = omit,
        search_before_date_filter: Union[Union[str, None], Omit] = omit,
        search_context_size: Union[
            Literal["low", "medium", "high", "full"], Omit
        ] = omit,
        search_domain_filter: Union[Union[Sequence[str], None], Omit] = omit,
        search_language_filter: Union[Union[Sequence[str], None], Omit] = omit,
        search_mode: Union[Union[Literal["web", "academic", "sec"], None], Omit] = omit,
        search_recency_filter: Union[
            Union[Literal["hour", "day", "week", "month", "year"], None], Omit
        ] = omit,
        search_type: Union[Union[Literal["web", "fast", "people"], None], Omit] = omit,
        snapshot_as_of: Union[datetime, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "ApiSearchResponseOutput":
        _body = ApiSearchRequestInput.model_validate(
            _without_omitted(
                {
                    "country": country,
                    "display_server_time": display_server_time,
                    "last_updated_after_filter": last_updated_after_filter,
                    "last_updated_before_filter": last_updated_before_filter,
                    "latitude": latitude,
                    "longitude": longitude,
                    "max_results": max_results,
                    "max_tokens": max_tokens,
                    "max_tokens_per_page": max_tokens_per_page,
                    "query": query,
                    "search_after_date_filter": search_after_date_filter,
                    "search_before_date_filter": search_before_date_filter,
                    "search_context_size": search_context_size,
                    "search_domain_filter": search_domain_filter,
                    "search_language_filter": search_language_filter,
                    "search_mode": search_mode,
                    "search_recency_filter": search_recency_filter,
                    "search_type": search_type,
                    "snapshot_as_of": snapshot_as_of,
                }
            )
        )
        _body_data = _body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "ApiSearchResponseOutput",
            self._post(
                "/search",
                cast_to=ApiSearchResponseOutput,
                body=_body_data,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class SkillsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> SkillsResourceWithRawResponse:
        return SkillsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SkillsResourceWithStreamingResponse:
        return SkillsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        file: FileInput,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "ManagedSkillOutput":
        _body = SkillBundleInput.model_validate(_without_omitted({"file": file}))
        _body_data = _body.model_dump(mode="python", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers(
            {
                "Content-Type": "multipart/form-data",
            }
        )
        _result = cast(
            "ManagedSkillOutput",
            self._post(
                "/v1/skills",
                cast_to=ManagedSkillOutput,
                files=_body_data,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    def delete(
        self,
        skill_id: str,
        *,
        expected_revision: str,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> None:
        if skill_id is None or (
            isinstance(skill_id, str) and not str.__str__(skill_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `skill_id` but received "
                + repr(skill_id)
            )
        _query_parameters = _without_omitted({"expected_revision": expected_revision})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            None,
            self._delete(
                "/v1/skills/{skill_id}".format(skill_id=_path_segment(skill_id)),
                cast_to=NoneType,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    def download(
        self,
        skill_id: str,
        *,
        revision: Union[str, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "SkillDownloadOutput":
        if skill_id is None or (
            isinstance(skill_id, str) and not str.__str__(skill_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `skill_id` but received "
                + repr(skill_id)
            )
        _query_parameters = _without_omitted({"revision": revision})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "SkillDownloadOutput",
            self._get(
                "/v1/skills/{skill_id}/download".format(
                    skill_id=_path_segment(skill_id)
                ),
                cast_to=SkillDownloadOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    def list(
        self,
        *,
        limit: Union[int, Omit] = omit,
        page_token: Union[str, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "SkillListOutput":
        _query_parameters = _without_omitted({"limit": limit, "page_token": page_token})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "SkillListOutput",
            self._get(
                "/v1/skills",
                cast_to=SkillListOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    def retrieve(
        self,
        skill_id: str,
        *,
        revision: Union[str, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "ManagedSkillOutput":
        if skill_id is None or (
            isinstance(skill_id, str) and not str.__str__(skill_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `skill_id` but received "
                + repr(skill_id)
            )
        _query_parameters = _without_omitted({"revision": revision})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "ManagedSkillOutput",
            self._get(
                "/v1/skills/{skill_id}".format(skill_id=_path_segment(skill_id)),
                cast_to=ManagedSkillOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    def update(
        self,
        skill_id: str,
        *,
        expected_revision: str,
        file: FileInput,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "ManagedSkillOutput":
        if skill_id is None or (
            isinstance(skill_id, str) and not str.__str__(skill_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `skill_id` but received "
                + repr(skill_id)
            )
        _body = SkillBundleInput.model_validate(_without_omitted({"file": file}))
        _body_data = _body.model_dump(mode="python", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({"expected_revision": expected_revision})
        _header_parameters = _without_omitted_headers(
            {
                "Content-Type": "multipart/form-data",
            }
        )
        _result = cast(
            "ManagedSkillOutput",
            self._put(
                "/v1/skills/{skill_id}".format(skill_id=_path_segment(skill_id)),
                cast_to=ManagedSkillOutput,
                files=_body_data,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    @cached_property
    def revisions(self) -> SkillsRevisionsResource:
        return SkillsRevisionsResource(self._client)


class AsyncChatCompletionsResourceWithRawResponse:
    def __init__(self, resource: AsyncChatCompletionsResource) -> None:
        self._resource = resource
        self.create = to_raw_response_wrapper(resource, "create")
        self.get = to_raw_response_wrapper(resource, "get")
        self.list = to_raw_response_wrapper(resource, "list")


class AsyncChatCompletionsResourceWithStreamingResponse:
    def __init__(self, resource: AsyncChatCompletionsResource) -> None:
        self._resource = resource
        self.create = to_streamed_response_wrapper(resource, "create")
        self.get = to_streamed_response_wrapper(resource, "get")
        self.list = to_streamed_response_wrapper(resource, "list")


class AsyncChatResourceWithRawResponse:
    def __init__(self, resource: AsyncChatResource) -> None:
        self._resource = resource

    @cached_property
    def completions(self) -> AsyncChatCompletionsResourceWithRawResponse:
        return AsyncChatCompletionsResourceWithRawResponse(self._resource.completions)


class AsyncChatResourceWithStreamingResponse:
    def __init__(self, resource: AsyncChatResource) -> None:
        self._resource = resource

    @cached_property
    def completions(self) -> AsyncChatCompletionsResourceWithStreamingResponse:
        return AsyncChatCompletionsResourceWithStreamingResponse(
            self._resource.completions
        )


class BrowserSessionsResourceWithRawResponse:
    def __init__(self, resource: BrowserSessionsResource) -> None:
        self._resource = resource
        self.create = to_raw_response_wrapper(resource, "create")
        self.delete = to_raw_response_wrapper(resource, "delete")


class BrowserSessionsResourceWithStreamingResponse:
    def __init__(self, resource: BrowserSessionsResource) -> None:
        self._resource = resource
        self.create = to_streamed_response_wrapper(resource, "create")
        self.delete = to_streamed_response_wrapper(resource, "delete")


class ChatCompletionsResourceWithRawResponse:
    def __init__(self, resource: ChatCompletionsResource) -> None:
        self._resource = resource
        self.create = to_raw_response_wrapper(resource, "create")


class ChatCompletionsResourceWithStreamingResponse:
    def __init__(self, resource: ChatCompletionsResource) -> None:
        self._resource = resource
        self.create = to_streamed_response_wrapper(resource, "create")


class MonitorsRunsResourceWithRawResponse:
    def __init__(self, resource: MonitorsRunsResource) -> None:
        self._resource = resource
        self.list = to_raw_response_wrapper(resource, "list")
        self.retrieve = to_raw_response_wrapper(resource, "retrieve")


class MonitorsRunsResourceWithStreamingResponse:
    def __init__(self, resource: MonitorsRunsResource) -> None:
        self._resource = resource
        self.list = to_streamed_response_wrapper(resource, "list")
        self.retrieve = to_streamed_response_wrapper(resource, "retrieve")


class MonitorsWebhookResourceWithRawResponse:
    def __init__(self, resource: MonitorsWebhookResource) -> None:
        self._resource = resource
        self.test = to_raw_response_wrapper(resource, "test")


class MonitorsWebhookResourceWithStreamingResponse:
    def __init__(self, resource: MonitorsWebhookResource) -> None:
        self._resource = resource
        self.test = to_streamed_response_wrapper(resource, "test")


class ResponsesFilesResourceWithRawResponse:
    def __init__(self, resource: ResponsesFilesResource) -> None:
        self._resource = resource
        self.content = to_raw_response_wrapper(resource, "content")
        self.list = to_raw_response_wrapper(resource, "list")


class ResponsesFilesResourceWithStreamingResponse:
    def __init__(self, resource: ResponsesFilesResource) -> None:
        self._resource = resource
        self.content = to_streamed_response_wrapper(resource, "content")
        self.list = to_streamed_response_wrapper(resource, "list")


class SkillsRevisionsResourceWithRawResponse:
    def __init__(self, resource: SkillsRevisionsResource) -> None:
        self._resource = resource
        self.list = to_raw_response_wrapper(resource, "list")


class SkillsRevisionsResourceWithStreamingResponse:
    def __init__(self, resource: SkillsRevisionsResource) -> None:
        self._resource = resource
        self.list = to_streamed_response_wrapper(resource, "list")


class AsyncResourceWithRawResponse:
    def __init__(self, resource: AsyncResource) -> None:
        self._resource = resource

    @cached_property
    def chat(self) -> AsyncChatResourceWithRawResponse:
        return AsyncChatResourceWithRawResponse(self._resource.chat)


class AsyncResourceWithStreamingResponse:
    def __init__(self, resource: AsyncResource) -> None:
        self._resource = resource

    @cached_property
    def chat(self) -> AsyncChatResourceWithStreamingResponse:
        return AsyncChatResourceWithStreamingResponse(self._resource.chat)


class BatchesResourceWithRawResponse:
    def __init__(self, resource: BatchesResource) -> None:
        self._resource = resource
        self.cancel = to_raw_response_wrapper(resource, "cancel")
        self.create = to_raw_response_wrapper(resource, "create")
        self.list = to_raw_response_wrapper(resource, "list")
        self.retrieve = to_raw_response_wrapper(resource, "retrieve")


class BatchesResourceWithStreamingResponse:
    def __init__(self, resource: BatchesResource) -> None:
        self._resource = resource
        self.cancel = to_streamed_response_wrapper(resource, "cancel")
        self.create = to_streamed_response_wrapper(resource, "create")
        self.list = to_streamed_response_wrapper(resource, "list")
        self.retrieve = to_streamed_response_wrapper(resource, "retrieve")


class BrowserResourceWithRawResponse:
    def __init__(self, resource: BrowserResource) -> None:
        self._resource = resource

    @cached_property
    def sessions(self) -> BrowserSessionsResourceWithRawResponse:
        return BrowserSessionsResourceWithRawResponse(self._resource.sessions)


class BrowserResourceWithStreamingResponse:
    def __init__(self, resource: BrowserResource) -> None:
        self._resource = resource

    @cached_property
    def sessions(self) -> BrowserSessionsResourceWithStreamingResponse:
        return BrowserSessionsResourceWithStreamingResponse(self._resource.sessions)


class ChatResourceWithRawResponse:
    def __init__(self, resource: ChatResource) -> None:
        self._resource = resource

    @cached_property
    def completions(self) -> ChatCompletionsResourceWithRawResponse:
        return ChatCompletionsResourceWithRawResponse(self._resource.completions)


class ChatResourceWithStreamingResponse:
    def __init__(self, resource: ChatResource) -> None:
        self._resource = resource

    @cached_property
    def completions(self) -> ChatCompletionsResourceWithStreamingResponse:
        return ChatCompletionsResourceWithStreamingResponse(self._resource.completions)


class ContextResourceWithRawResponse:
    def __init__(self, resource: ContextResource) -> None:
        self._resource = resource
        self.create = to_raw_response_wrapper(resource, "create")


class ContextResourceWithStreamingResponse:
    def __init__(self, resource: ContextResource) -> None:
        self._resource = resource
        self.create = to_streamed_response_wrapper(resource, "create")


class ContextualizedEmbeddingsResourceWithRawResponse:
    def __init__(self, resource: ContextualizedEmbeddingsResource) -> None:
        self._resource = resource
        self.create = to_raw_response_wrapper(resource, "create")


class ContextualizedEmbeddingsResourceWithStreamingResponse:
    def __init__(self, resource: ContextualizedEmbeddingsResource) -> None:
        self._resource = resource
        self.create = to_streamed_response_wrapper(resource, "create")


class DecisionsResourceWithRawResponse:
    def __init__(self, resource: DecisionsResource) -> None:
        self._resource = resource
        self.create = to_raw_response_wrapper(resource, "create")


class DecisionsResourceWithStreamingResponse:
    def __init__(self, resource: DecisionsResource) -> None:
        self._resource = resource
        self.create = to_streamed_response_wrapper(resource, "create")


class EmbeddingsResourceWithRawResponse:
    def __init__(self, resource: EmbeddingsResource) -> None:
        self._resource = resource
        self.create = to_raw_response_wrapper(resource, "create")


class EmbeddingsResourceWithStreamingResponse:
    def __init__(self, resource: EmbeddingsResource) -> None:
        self._resource = resource
        self.create = to_streamed_response_wrapper(resource, "create")


class FilesResourceWithRawResponse:
    def __init__(self, resource: FilesResource) -> None:
        self._resource = resource
        self.content = to_raw_response_wrapper(resource, "content")
        self.create = to_raw_response_wrapper(resource, "create")
        self.delete = to_raw_response_wrapper(resource, "delete")
        self.list = to_raw_response_wrapper(resource, "list")
        self.retrieve = to_raw_response_wrapper(resource, "retrieve")


class FilesResourceWithStreamingResponse:
    def __init__(self, resource: FilesResource) -> None:
        self._resource = resource
        self.content = to_streamed_response_wrapper(resource, "content")
        self.create = to_streamed_response_wrapper(resource, "create")
        self.delete = to_streamed_response_wrapper(resource, "delete")
        self.list = to_streamed_response_wrapper(resource, "list")
        self.retrieve = to_streamed_response_wrapper(resource, "retrieve")


class ModelsResourceWithRawResponse:
    def __init__(self, resource: ModelsResource) -> None:
        self._resource = resource
        self.list = to_raw_response_wrapper(resource, "list")


class ModelsResourceWithStreamingResponse:
    def __init__(self, resource: ModelsResource) -> None:
        self._resource = resource
        self.list = to_streamed_response_wrapper(resource, "list")


class MonitorsResourceWithRawResponse:
    def __init__(self, resource: MonitorsResource) -> None:
        self._resource = resource
        self.create = to_raw_response_wrapper(resource, "create")
        self.delete = to_raw_response_wrapper(resource, "delete")
        self.list = to_raw_response_wrapper(resource, "list")
        self.pause = to_raw_response_wrapper(resource, "pause")
        self.resume = to_raw_response_wrapper(resource, "resume")
        self.retrieve = to_raw_response_wrapper(resource, "retrieve")
        self.run = to_raw_response_wrapper(resource, "run")
        self.update = to_raw_response_wrapper(resource, "update")

    @cached_property
    def runs(self) -> MonitorsRunsResourceWithRawResponse:
        return MonitorsRunsResourceWithRawResponse(self._resource.runs)

    @cached_property
    def webhook(self) -> MonitorsWebhookResourceWithRawResponse:
        return MonitorsWebhookResourceWithRawResponse(self._resource.webhook)


class MonitorsResourceWithStreamingResponse:
    def __init__(self, resource: MonitorsResource) -> None:
        self._resource = resource
        self.create = to_streamed_response_wrapper(resource, "create")
        self.delete = to_streamed_response_wrapper(resource, "delete")
        self.list = to_streamed_response_wrapper(resource, "list")
        self.pause = to_streamed_response_wrapper(resource, "pause")
        self.resume = to_streamed_response_wrapper(resource, "resume")
        self.retrieve = to_streamed_response_wrapper(resource, "retrieve")
        self.run = to_streamed_response_wrapper(resource, "run")
        self.update = to_streamed_response_wrapper(resource, "update")

    @cached_property
    def runs(self) -> MonitorsRunsResourceWithStreamingResponse:
        return MonitorsRunsResourceWithStreamingResponse(self._resource.runs)

    @cached_property
    def webhook(self) -> MonitorsWebhookResourceWithStreamingResponse:
        return MonitorsWebhookResourceWithStreamingResponse(self._resource.webhook)


class ResponsesResourceWithRawResponse:
    def __init__(self, resource: ResponsesResource) -> None:
        self._resource = resource
        self.cancel = to_raw_response_wrapper(resource, "cancel")
        self.create = to_raw_response_wrapper(resource, "create")
        self.retrieve = to_raw_response_wrapper(resource, "retrieve")

    @cached_property
    def files(self) -> ResponsesFilesResourceWithRawResponse:
        return ResponsesFilesResourceWithRawResponse(self._resource.files)


class ResponsesResourceWithStreamingResponse:
    def __init__(self, resource: ResponsesResource) -> None:
        self._resource = resource
        self.cancel = to_streamed_response_wrapper(resource, "cancel")
        self.create = to_streamed_response_wrapper(resource, "create")
        self.retrieve = to_streamed_response_wrapper(resource, "retrieve")

    @cached_property
    def files(self) -> ResponsesFilesResourceWithStreamingResponse:
        return ResponsesFilesResourceWithStreamingResponse(self._resource.files)


class SearchResourceWithRawResponse:
    def __init__(self, resource: SearchResource) -> None:
        self._resource = resource
        self.create = to_raw_response_wrapper(resource, "create")


class SearchResourceWithStreamingResponse:
    def __init__(self, resource: SearchResource) -> None:
        self._resource = resource
        self.create = to_streamed_response_wrapper(resource, "create")


class SkillsResourceWithRawResponse:
    def __init__(self, resource: SkillsResource) -> None:
        self._resource = resource
        self.create = to_raw_response_wrapper(resource, "create")
        self.delete = to_raw_response_wrapper(resource, "delete")
        self.download = to_raw_response_wrapper(resource, "download")
        self.list = to_raw_response_wrapper(resource, "list")
        self.retrieve = to_raw_response_wrapper(resource, "retrieve")
        self.update = to_raw_response_wrapper(resource, "update")

    @cached_property
    def revisions(self) -> SkillsRevisionsResourceWithRawResponse:
        return SkillsRevisionsResourceWithRawResponse(self._resource.revisions)


class SkillsResourceWithStreamingResponse:
    def __init__(self, resource: SkillsResource) -> None:
        self._resource = resource
        self.create = to_streamed_response_wrapper(resource, "create")
        self.delete = to_streamed_response_wrapper(resource, "delete")
        self.download = to_streamed_response_wrapper(resource, "download")
        self.list = to_streamed_response_wrapper(resource, "list")
        self.retrieve = to_streamed_response_wrapper(resource, "retrieve")
        self.update = to_streamed_response_wrapper(resource, "update")

    @cached_property
    def revisions(self) -> SkillsRevisionsResourceWithStreamingResponse:
        return SkillsRevisionsResourceWithStreamingResponse(self._resource.revisions)


class PerplexitySdk(SyncAPIResource):
    @cached_property
    def async_(self) -> AsyncResource:
        return AsyncResource(self._client)

    @cached_property
    def batches(self) -> BatchesResource:
        return BatchesResource(self._client)

    @cached_property
    def browser(self) -> BrowserResource:
        return BrowserResource(self._client)

    @cached_property
    def chat(self) -> ChatResource:
        return ChatResource(self._client)

    @cached_property
    def context(self) -> ContextResource:
        return ContextResource(self._client)

    @cached_property
    def contextualized_embeddings(self) -> ContextualizedEmbeddingsResource:
        return ContextualizedEmbeddingsResource(self._client)

    @cached_property
    def decisions(self) -> DecisionsResource:
        return DecisionsResource(self._client)

    @cached_property
    def embeddings(self) -> EmbeddingsResource:
        return EmbeddingsResource(self._client)

    @cached_property
    def files(self) -> FilesResource:
        return FilesResource(self._client)

    @cached_property
    def models(self) -> ModelsResource:
        return ModelsResource(self._client)

    @cached_property
    def monitors(self) -> MonitorsResource:
        return MonitorsResource(self._client)

    @cached_property
    def responses(self) -> ResponsesResource:
        return ResponsesResource(self._client)

    @cached_property
    def search(self) -> SearchResource:
        return SearchResource(self._client)

    @cached_property
    def skills(self) -> SkillsResource:
        return SkillsResource(self._client)


class AsyncClientAsyncChatCompletionsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(
        self,
    ) -> AsyncClientAsyncChatCompletionsResourceWithRawResponse:
        return AsyncClientAsyncChatCompletionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(
        self,
    ) -> AsyncClientAsyncChatCompletionsResourceWithStreamingResponse:
        return AsyncClientAsyncChatCompletionsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        request: Union["ApiChatCompletionsRequestInput", Mapping[str, object]],
        idempotency_key: Union[Union[str, None], Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "AsyncApiChatCompletionsResponseOutput":
        _body = AsyncApiChatCompletionsRequestInput.model_validate(
            _without_omitted({"idempotency_key": idempotency_key, "request": request})
        )
        _body_data = _body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "AsyncApiChatCompletionsResponseOutput",
            await self._post(
                "/async/chat/completions",
                cast_to=AsyncApiChatCompletionsResponseOutput,
                body=_body_data,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    async def get(
        self,
        api_request: str,
        *,
        local_mode: Union[bool, Omit] = omit,
        x_client_env: Union[str, Omit] = omit,
        x_client_name: Union[str, Omit] = omit,
        x_created_at_epoch_seconds: Union[str, Omit] = omit,
        x_request_time: Union[str, Omit] = omit,
        x_usage_tier: Union[str, Omit] = omit,
        x_user_id: Union[str, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "AsyncApiChatCompletionsResponseOutput":
        if api_request is None or (
            isinstance(api_request, str) and not str.__str__(api_request)
        ):
            raise ValueError(
                "Expected a non-empty value for `api_request` but received "
                + repr(api_request)
            )
        _query_parameters = _without_omitted({"local_mode": local_mode})
        _header_parameters = _without_omitted_headers(
            {
                "x-client-env": x_client_env,
                "x-client-name": x_client_name,
                "x-created-at-epoch-seconds": x_created_at_epoch_seconds,
                "x-request-time": x_request_time,
                "x-usage-tier": x_usage_tier,
                "x-user-id": x_user_id,
            }
        )
        _result = cast(
            "AsyncApiChatCompletionsResponseOutput",
            await self._get(
                "/async/chat/completions/{api_request}".format(
                    api_request=_path_segment(api_request)
                ),
                cast_to=AsyncApiChatCompletionsResponseOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    async def list(
        self,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "ListAsyncApiChatCompletionsResponseOutput":
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "ListAsyncApiChatCompletionsResponseOutput",
            await self._get(
                "/async/chat/completions",
                cast_to=ListAsyncApiChatCompletionsResponseOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class AsyncClientAsyncChatResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncClientAsyncChatResourceWithRawResponse:
        return AsyncClientAsyncChatResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(
        self,
    ) -> AsyncClientAsyncChatResourceWithStreamingResponse:
        return AsyncClientAsyncChatResourceWithStreamingResponse(self)

    @cached_property
    def completions(self) -> AsyncClientAsyncChatCompletionsResource:
        return AsyncClientAsyncChatCompletionsResource(self._client)


class AsyncClientBrowserSessionsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncClientBrowserSessionsResourceWithRawResponse:
        return AsyncClientBrowserSessionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(
        self,
    ) -> AsyncClientBrowserSessionsResourceWithStreamingResponse:
        return AsyncClientBrowserSessionsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "BrowserSessionResponseOutput":
        _body = CreateBrowserSessionRequestInput.model_validate(_without_omitted({}))
        _body_data = _body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "BrowserSessionResponseOutput",
            await self._post(
                "/v1/browser/sessions",
                cast_to=BrowserSessionResponseOutput,
                body=_body_data,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    async def delete(
        self,
        session_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> None:
        if session_id is None or (
            isinstance(session_id, str) and not str.__str__(session_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `session_id` but received "
                + repr(session_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            None,
            await self._delete(
                "/v1/browser/sessions/{session_id}".format(
                    session_id=_path_segment(session_id)
                ),
                cast_to=NoneType,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class AsyncClientChatCompletionsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncClientChatCompletionsResourceWithRawResponse:
        return AsyncClientChatCompletionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(
        self,
    ) -> AsyncClientChatCompletionsResourceWithStreamingResponse:
        return AsyncClientChatCompletionsResourceWithStreamingResponse(self)

    @overload
    async def create(
        self,
        *,
        messages: Sequence[Union["ChatMessageInputInput", Mapping[str, object]]],
        model: str,
        _debug_pro_search: Union[bool, Omit] = omit,
        _force_new_agent: Union[Union[bool, None], Omit] = omit,
        _inputs: Union[Union[Sequence[int], None], Omit] = omit,
        _prompt_token_length: Union[Union[int, None], Omit] = omit,
        best_of: Union[Union[int, None], Omit] = omit,
        country: Union[Union[str, None], Omit] = omit,
        cum_logprobs: Union[Union[bool, None], Omit] = omit,
        disable_search: Union[Union[bool, None], Omit] = omit,
        diverse_first_token: Union[Union[bool, None], Omit] = omit,
        enable_search_classifier: Union[Union[bool, None], Omit] = omit,
        file_workspace_id: Union[Union[str, None], Omit] = omit,
        frequency_penalty: Union[Union[float, None], Omit] = omit,
        has_image_url: Union[bool, Omit] = omit,
        image_domain_filter: Union[Union[Sequence[str], None], Omit] = omit,
        image_format_filter: Union[Union[Sequence[str], None], Omit] = omit,
        language_preference: Union[Union[str, None], Omit] = omit,
        last_updated_after_filter: Union[Union[str, None], Omit] = omit,
        last_updated_before_filter: Union[Union[str, None], Omit] = omit,
        latitude: Union[Union[float, None], Omit] = omit,
        logprobs: Union[Union[bool, None], Omit] = omit,
        longitude: Union[Union[float, None], Omit] = omit,
        max_tokens: Union[Union[int, None], Omit] = omit,
        n: Union[Union[int, None], Omit] = omit,
        num_images: Union[int, Omit] = omit,
        num_search_results: Union[int, Omit] = omit,
        parallel_tool_calls: Union[Union[bool, None], Omit] = omit,
        presence_penalty: Union[Union[float, None], Omit] = omit,
        ranking_model: Union[Union[str, None], Omit] = omit,
        reasoning_effort: Union[
            Union[Literal["minimal", "low", "medium", "high"], None], Omit
        ] = omit,
        response_format: Union[
            Union[
                Union["ResponseFormatTextInput", Mapping[str, object]],
                Union["ResponseFormatJSONSchemaInput", Mapping[str, object]],
                Union["ResponseFormatRegexInput", Mapping[str, object]],
                None,
            ],
            Omit,
        ] = omit,
        response_formatting_locale: Union[Union[str, None], Omit] = omit,
        response_metadata: Union[Union[dict[str, Any], None], Omit] = omit,
        return_images: Union[Union[bool, None], Omit] = omit,
        return_related_questions: Union[Union[bool, None], Omit] = omit,
        safe_search: Union[Union[bool, None], Omit] = omit,
        search_after_date_filter: Union[Union[str, None], Omit] = omit,
        search_before_date_filter: Union[Union[str, None], Omit] = omit,
        search_domain_filter: Union[Union[Sequence[str], None], Omit] = omit,
        search_internal_properties: Union[Union[dict[str, Any], None], Omit] = omit,
        search_language_filter: Union[Union[Sequence[str], None], Omit] = omit,
        search_mode: Union[Union[Literal["web", "academic", "sec"], None], Omit] = omit,
        search_recency_filter: Union[
            Union[Literal["hour", "day", "week", "month", "year"], None], Omit
        ] = omit,
        search_tenant: Union[Union[str, None], Omit] = omit,
        stop: Union[Union[str, Sequence[str], None], Omit] = omit,
        stream: Union[Literal[False], Omit] = omit,
        stream_mode: Union[Literal["full", "concise"], Omit] = omit,
        temperature: Union[Union[float, None], Omit] = omit,
        thread_id: Union[Union[str, None], Omit] = omit,
        tool_choice: Union[
            Union[Literal["none", "auto", "required"], None], Omit
        ] = omit,
        tools: Union[
            Union[Sequence[Union["ToolSpecInput", Mapping[str, object]]], None], Omit
        ] = omit,
        top_k: Union[Union[int, None], Omit] = omit,
        top_logprobs: Union[Union[int, None], Omit] = omit,
        top_p: Union[Union[float, None], Omit] = omit,
        updated_after_timestamp: Union[Union[int, None], Omit] = omit,
        updated_before_timestamp: Union[Union[int, None], Omit] = omit,
        use_threads: Union[Union[bool, None], Omit] = omit,
        user_original_query: Union[Union[str, None], Omit] = omit,
        web_search_options: Union[
            Union["WebSearchOptionsInput", Mapping[str, object]], Omit
        ] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> CompletionResponseOutput: ...
    @overload
    async def create(
        self,
        *,
        messages: Sequence[Union["ChatMessageInputInput", Mapping[str, object]]],
        model: str,
        _debug_pro_search: Union[bool, Omit] = omit,
        _force_new_agent: Union[Union[bool, None], Omit] = omit,
        _inputs: Union[Union[Sequence[int], None], Omit] = omit,
        _prompt_token_length: Union[Union[int, None], Omit] = omit,
        best_of: Union[Union[int, None], Omit] = omit,
        country: Union[Union[str, None], Omit] = omit,
        cum_logprobs: Union[Union[bool, None], Omit] = omit,
        disable_search: Union[Union[bool, None], Omit] = omit,
        diverse_first_token: Union[Union[bool, None], Omit] = omit,
        enable_search_classifier: Union[Union[bool, None], Omit] = omit,
        file_workspace_id: Union[Union[str, None], Omit] = omit,
        frequency_penalty: Union[Union[float, None], Omit] = omit,
        has_image_url: Union[bool, Omit] = omit,
        image_domain_filter: Union[Union[Sequence[str], None], Omit] = omit,
        image_format_filter: Union[Union[Sequence[str], None], Omit] = omit,
        language_preference: Union[Union[str, None], Omit] = omit,
        last_updated_after_filter: Union[Union[str, None], Omit] = omit,
        last_updated_before_filter: Union[Union[str, None], Omit] = omit,
        latitude: Union[Union[float, None], Omit] = omit,
        logprobs: Union[Union[bool, None], Omit] = omit,
        longitude: Union[Union[float, None], Omit] = omit,
        max_tokens: Union[Union[int, None], Omit] = omit,
        n: Union[Union[int, None], Omit] = omit,
        num_images: Union[int, Omit] = omit,
        num_search_results: Union[int, Omit] = omit,
        parallel_tool_calls: Union[Union[bool, None], Omit] = omit,
        presence_penalty: Union[Union[float, None], Omit] = omit,
        ranking_model: Union[Union[str, None], Omit] = omit,
        reasoning_effort: Union[
            Union[Literal["minimal", "low", "medium", "high"], None], Omit
        ] = omit,
        response_format: Union[
            Union[
                Union["ResponseFormatTextInput", Mapping[str, object]],
                Union["ResponseFormatJSONSchemaInput", Mapping[str, object]],
                Union["ResponseFormatRegexInput", Mapping[str, object]],
                None,
            ],
            Omit,
        ] = omit,
        response_formatting_locale: Union[Union[str, None], Omit] = omit,
        response_metadata: Union[Union[dict[str, Any], None], Omit] = omit,
        return_images: Union[Union[bool, None], Omit] = omit,
        return_related_questions: Union[Union[bool, None], Omit] = omit,
        safe_search: Union[Union[bool, None], Omit] = omit,
        search_after_date_filter: Union[Union[str, None], Omit] = omit,
        search_before_date_filter: Union[Union[str, None], Omit] = omit,
        search_domain_filter: Union[Union[Sequence[str], None], Omit] = omit,
        search_internal_properties: Union[Union[dict[str, Any], None], Omit] = omit,
        search_language_filter: Union[Union[Sequence[str], None], Omit] = omit,
        search_mode: Union[Union[Literal["web", "academic", "sec"], None], Omit] = omit,
        search_recency_filter: Union[
            Union[Literal["hour", "day", "week", "month", "year"], None], Omit
        ] = omit,
        search_tenant: Union[Union[str, None], Omit] = omit,
        stop: Union[Union[str, Sequence[str], None], Omit] = omit,
        stream: Literal[True],
        stream_mode: Union[Literal["full", "concise"], Omit] = omit,
        temperature: Union[Union[float, None], Omit] = omit,
        thread_id: Union[Union[str, None], Omit] = omit,
        tool_choice: Union[
            Union[Literal["none", "auto", "required"], None], Omit
        ] = omit,
        tools: Union[
            Union[Sequence[Union["ToolSpecInput", Mapping[str, object]]], None], Omit
        ] = omit,
        top_k: Union[Union[int, None], Omit] = omit,
        top_logprobs: Union[Union[int, None], Omit] = omit,
        top_p: Union[Union[float, None], Omit] = omit,
        updated_after_timestamp: Union[Union[int, None], Omit] = omit,
        updated_before_timestamp: Union[Union[int, None], Omit] = omit,
        use_threads: Union[Union[bool, None], Omit] = omit,
        user_original_query: Union[Union[str, None], Omit] = omit,
        web_search_options: Union[
            Union["WebSearchOptionsInput", Mapping[str, object]], Omit
        ] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> AsyncStream["CompletionResponseOutput"]: ...
    async def create(
        self,
        *,
        messages: Sequence[Union["ChatMessageInputInput", Mapping[str, object]]],
        model: str,
        _debug_pro_search: Union[bool, Omit] = omit,
        _force_new_agent: Union[Union[bool, None], Omit] = omit,
        _inputs: Union[Union[Sequence[int], None], Omit] = omit,
        _prompt_token_length: Union[Union[int, None], Omit] = omit,
        best_of: Union[Union[int, None], Omit] = omit,
        country: Union[Union[str, None], Omit] = omit,
        cum_logprobs: Union[Union[bool, None], Omit] = omit,
        disable_search: Union[Union[bool, None], Omit] = omit,
        diverse_first_token: Union[Union[bool, None], Omit] = omit,
        enable_search_classifier: Union[Union[bool, None], Omit] = omit,
        file_workspace_id: Union[Union[str, None], Omit] = omit,
        frequency_penalty: Union[Union[float, None], Omit] = omit,
        has_image_url: Union[bool, Omit] = omit,
        image_domain_filter: Union[Union[Sequence[str], None], Omit] = omit,
        image_format_filter: Union[Union[Sequence[str], None], Omit] = omit,
        language_preference: Union[Union[str, None], Omit] = omit,
        last_updated_after_filter: Union[Union[str, None], Omit] = omit,
        last_updated_before_filter: Union[Union[str, None], Omit] = omit,
        latitude: Union[Union[float, None], Omit] = omit,
        logprobs: Union[Union[bool, None], Omit] = omit,
        longitude: Union[Union[float, None], Omit] = omit,
        max_tokens: Union[Union[int, None], Omit] = omit,
        n: Union[Union[int, None], Omit] = omit,
        num_images: Union[int, Omit] = omit,
        num_search_results: Union[int, Omit] = omit,
        parallel_tool_calls: Union[Union[bool, None], Omit] = omit,
        presence_penalty: Union[Union[float, None], Omit] = omit,
        ranking_model: Union[Union[str, None], Omit] = omit,
        reasoning_effort: Union[
            Union[Literal["minimal", "low", "medium", "high"], None], Omit
        ] = omit,
        response_format: Union[
            Union[
                Union["ResponseFormatTextInput", Mapping[str, object]],
                Union["ResponseFormatJSONSchemaInput", Mapping[str, object]],
                Union["ResponseFormatRegexInput", Mapping[str, object]],
                None,
            ],
            Omit,
        ] = omit,
        response_formatting_locale: Union[Union[str, None], Omit] = omit,
        response_metadata: Union[Union[dict[str, Any], None], Omit] = omit,
        return_images: Union[Union[bool, None], Omit] = omit,
        return_related_questions: Union[Union[bool, None], Omit] = omit,
        safe_search: Union[Union[bool, None], Omit] = omit,
        search_after_date_filter: Union[Union[str, None], Omit] = omit,
        search_before_date_filter: Union[Union[str, None], Omit] = omit,
        search_domain_filter: Union[Union[Sequence[str], None], Omit] = omit,
        search_internal_properties: Union[Union[dict[str, Any], None], Omit] = omit,
        search_language_filter: Union[Union[Sequence[str], None], Omit] = omit,
        search_mode: Union[Union[Literal["web", "academic", "sec"], None], Omit] = omit,
        search_recency_filter: Union[
            Union[Literal["hour", "day", "week", "month", "year"], None], Omit
        ] = omit,
        search_tenant: Union[Union[str, None], Omit] = omit,
        stop: Union[Union[str, Sequence[str], None], Omit] = omit,
        stream: Union[Union[bool, None], Omit] = omit,
        stream_mode: Union[Literal["full", "concise"], Omit] = omit,
        temperature: Union[Union[float, None], Omit] = omit,
        thread_id: Union[Union[str, None], Omit] = omit,
        tool_choice: Union[
            Union[Literal["none", "auto", "required"], None], Omit
        ] = omit,
        tools: Union[
            Union[Sequence[Union["ToolSpecInput", Mapping[str, object]]], None], Omit
        ] = omit,
        top_k: Union[Union[int, None], Omit] = omit,
        top_logprobs: Union[Union[int, None], Omit] = omit,
        top_p: Union[Union[float, None], Omit] = omit,
        updated_after_timestamp: Union[Union[int, None], Omit] = omit,
        updated_before_timestamp: Union[Union[int, None], Omit] = omit,
        use_threads: Union[Union[bool, None], Omit] = omit,
        user_original_query: Union[Union[str, None], Omit] = omit,
        web_search_options: Union[
            Union["WebSearchOptionsInput", Mapping[str, object]], Omit
        ] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> Union["CompletionResponseOutput", AsyncStream["CompletionResponseOutput"]]:
        _body = ApiChatCompletionsRequestInput.model_validate(
            _without_omitted(
                {
                    "_debug_pro_search": _debug_pro_search,
                    "_force_new_agent": _force_new_agent,
                    "_inputs": _inputs,
                    "_prompt_token_length": _prompt_token_length,
                    "best_of": best_of,
                    "country": country,
                    "cum_logprobs": cum_logprobs,
                    "disable_search": disable_search,
                    "diverse_first_token": diverse_first_token,
                    "enable_search_classifier": enable_search_classifier,
                    "file_workspace_id": file_workspace_id,
                    "frequency_penalty": frequency_penalty,
                    "has_image_url": has_image_url,
                    "image_domain_filter": image_domain_filter,
                    "image_format_filter": image_format_filter,
                    "language_preference": language_preference,
                    "last_updated_after_filter": last_updated_after_filter,
                    "last_updated_before_filter": last_updated_before_filter,
                    "latitude": latitude,
                    "logprobs": logprobs,
                    "longitude": longitude,
                    "max_tokens": max_tokens,
                    "messages": messages,
                    "model": model,
                    "n": n,
                    "num_images": num_images,
                    "num_search_results": num_search_results,
                    "parallel_tool_calls": parallel_tool_calls,
                    "presence_penalty": presence_penalty,
                    "ranking_model": ranking_model,
                    "reasoning_effort": reasoning_effort,
                    "response_format": response_format,
                    "response_formatting_locale": response_formatting_locale,
                    "response_metadata": response_metadata,
                    "return_images": return_images,
                    "return_related_questions": return_related_questions,
                    "safe_search": safe_search,
                    "search_after_date_filter": search_after_date_filter,
                    "search_before_date_filter": search_before_date_filter,
                    "search_domain_filter": search_domain_filter,
                    "search_internal_properties": search_internal_properties,
                    "search_language_filter": search_language_filter,
                    "search_mode": search_mode,
                    "search_recency_filter": search_recency_filter,
                    "search_tenant": search_tenant,
                    "stop": stop,
                    "stream": stream,
                    "stream_mode": stream_mode,
                    "temperature": temperature,
                    "thread_id": thread_id,
                    "tool_choice": tool_choice,
                    "tools": tools,
                    "top_k": top_k,
                    "top_logprobs": top_logprobs,
                    "top_p": top_p,
                    "updated_after_timestamp": updated_after_timestamp,
                    "updated_before_timestamp": updated_before_timestamp,
                    "use_threads": use_threads,
                    "user_original_query": user_original_query,
                    "web_search_options": web_search_options,
                }
            )
        )
        _body_data = _body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            Union["CompletionResponseOutput", AsyncStream["CompletionResponseOutput"]],
            await self._post(
                "/chat/completions",
                cast_to=CompletionResponseOutput,
                body=_body_data,
                stream=stream is True,
                stream_cls=AsyncStream["CompletionResponseOutput"],
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class AsyncClientMonitorsRunsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncClientMonitorsRunsResourceWithRawResponse:
        return AsyncClientMonitorsRunsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(
        self,
    ) -> AsyncClientMonitorsRunsResourceWithStreamingResponse:
        return AsyncClientMonitorsRunsResourceWithStreamingResponse(self)

    async def list(
        self,
        monitor_id: str,
        *,
        after: Union[str, Omit] = omit,
        limit: Union[int, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "MonitorRunListOutput":
        if monitor_id is None or (
            isinstance(monitor_id, str) and not str.__str__(monitor_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `monitor_id` but received "
                + repr(monitor_id)
            )
        _query_parameters = _without_omitted({"after": after, "limit": limit})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "MonitorRunListOutput",
            await self._get(
                "/v1/monitors/{monitor_id}/runs".format(
                    monitor_id=_path_segment(monitor_id)
                ),
                cast_to=MonitorRunListOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    async def retrieve(
        self,
        run_id: str,
        *,
        monitor_id: str,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "MonitorRunOutput":
        if monitor_id is None or (
            isinstance(monitor_id, str) and not str.__str__(monitor_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `monitor_id` but received "
                + repr(monitor_id)
            )
        if run_id is None or (isinstance(run_id, str) and not str.__str__(run_id)):
            raise ValueError(
                "Expected a non-empty value for `run_id` but received " + repr(run_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "MonitorRunOutput",
            await self._get(
                "/v1/monitors/{monitor_id}/runs/{run_id}".format(
                    monitor_id=_path_segment(monitor_id), run_id=_path_segment(run_id)
                ),
                cast_to=MonitorRunOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class AsyncClientMonitorsWebhookResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncClientMonitorsWebhookResourceWithRawResponse:
        return AsyncClientMonitorsWebhookResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(
        self,
    ) -> AsyncClientMonitorsWebhookResourceWithStreamingResponse:
        return AsyncClientMonitorsWebhookResourceWithStreamingResponse(self)

    async def test(
        self,
        monitor_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "MonitorWebhookTestOutput":
        if monitor_id is None or (
            isinstance(monitor_id, str) and not str.__str__(monitor_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `monitor_id` but received "
                + repr(monitor_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "MonitorWebhookTestOutput",
            await self._post(
                "/v1/monitors/{monitor_id}/webhook/test".format(
                    monitor_id=_path_segment(monitor_id)
                ),
                cast_to=MonitorWebhookTestOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class AsyncClientResponsesFilesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncClientResponsesFilesResourceWithRawResponse:
        return AsyncClientResponsesFilesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(
        self,
    ) -> AsyncClientResponsesFilesResourceWithStreamingResponse:
        return AsyncClientResponsesFilesResourceWithStreamingResponse(self)

    async def content(
        self,
        file_id: str,
        *,
        response_id: str,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> AsyncBinaryAPIResponse:
        if file_id is None or (isinstance(file_id, str) and not str.__str__(file_id)):
            raise ValueError(
                "Expected a non-empty value for `file_id` but received " + repr(file_id)
            )
        if response_id is None or (
            isinstance(response_id, str) and not str.__str__(response_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `response_id` but received "
                + repr(response_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers(
            {"Accept": "application/octet-stream"}
        )
        _result = cast(
            AsyncBinaryAPIResponse,
            await self._get(
                "/v1/responses/{response_id}/files/{file_id}/content".format(
                    file_id=_path_segment(file_id),
                    response_id=_path_segment(response_id),
                ),
                cast_to=AsyncBinaryAPIResponse,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    async def list(
        self,
        response_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "ResponseFileListOutput":
        if response_id is None or (
            isinstance(response_id, str) and not str.__str__(response_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `response_id` but received "
                + repr(response_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "ResponseFileListOutput",
            await self._get(
                "/v1/responses/{response_id}/files".format(
                    response_id=_path_segment(response_id)
                ),
                cast_to=ResponseFileListOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class AsyncClientSkillsRevisionsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncClientSkillsRevisionsResourceWithRawResponse:
        return AsyncClientSkillsRevisionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(
        self,
    ) -> AsyncClientSkillsRevisionsResourceWithStreamingResponse:
        return AsyncClientSkillsRevisionsResourceWithStreamingResponse(self)

    async def list(
        self,
        skill_id: str,
        *,
        limit: Union[int, Omit] = omit,
        page_token: Union[str, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "SkillRevisionListOutput":
        if skill_id is None or (
            isinstance(skill_id, str) and not str.__str__(skill_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `skill_id` but received "
                + repr(skill_id)
            )
        _query_parameters = _without_omitted({"limit": limit, "page_token": page_token})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "SkillRevisionListOutput",
            await self._get(
                "/v1/skills/{skill_id}/revisions".format(
                    skill_id=_path_segment(skill_id)
                ),
                cast_to=SkillRevisionListOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class AsyncClientAsyncResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncClientAsyncResourceWithRawResponse:
        return AsyncClientAsyncResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncClientAsyncResourceWithStreamingResponse:
        return AsyncClientAsyncResourceWithStreamingResponse(self)

    @cached_property
    def chat(self) -> AsyncClientAsyncChatResource:
        return AsyncClientAsyncChatResource(self._client)


class AsyncClientBatchesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncClientBatchesResourceWithRawResponse:
        return AsyncClientBatchesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(
        self,
    ) -> AsyncClientBatchesResourceWithStreamingResponse:
        return AsyncClientBatchesResourceWithStreamingResponse(self)

    async def cancel(
        self,
        batch_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "BatchOutput":
        if batch_id is None or (
            isinstance(batch_id, str) and not str.__str__(batch_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `batch_id` but received "
                + repr(batch_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "BatchOutput",
            await self._post(
                "/v1/batches/{batch_id}/cancel".format(
                    batch_id=_path_segment(batch_id)
                ),
                cast_to=BatchOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    async def create(
        self,
        *,
        endpoint: Literal["/v1/responses"],
        input_file_id: str,
        idempotency_key: Union[str, Omit] = omit,
        completion_window: Union[Literal["24h"], Omit] = omit,
        metadata: Union[Union[dict[str, str], None], Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "BatchOutput":
        _body = BatchCreateRequestInput.model_validate(
            _without_omitted(
                {
                    "completion_window": completion_window,
                    "endpoint": endpoint,
                    "input_file_id": input_file_id,
                    "metadata": metadata,
                }
            )
        )
        _body_data = _body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers(
            {"Idempotency-Key": idempotency_key}
        )
        _result = cast(
            "BatchOutput",
            await self._post(
                "/v1/batches",
                cast_to=BatchOutput,
                body=_body_data,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    async def list(
        self,
        *,
        after: Union[str, Omit] = omit,
        limit: Union[int, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "BatchListOutput":
        _query_parameters = _without_omitted({"after": after, "limit": limit})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "BatchListOutput",
            await self._get(
                "/v1/batches",
                cast_to=BatchListOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    async def retrieve(
        self,
        batch_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "BatchOutput":
        if batch_id is None or (
            isinstance(batch_id, str) and not str.__str__(batch_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `batch_id` but received "
                + repr(batch_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "BatchOutput",
            await self._get(
                "/v1/batches/{batch_id}".format(batch_id=_path_segment(batch_id)),
                cast_to=BatchOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class AsyncClientBrowserResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncClientBrowserResourceWithRawResponse:
        return AsyncClientBrowserResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(
        self,
    ) -> AsyncClientBrowserResourceWithStreamingResponse:
        return AsyncClientBrowserResourceWithStreamingResponse(self)

    @cached_property
    def sessions(self) -> AsyncClientBrowserSessionsResource:
        return AsyncClientBrowserSessionsResource(self._client)


class AsyncClientChatResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncClientChatResourceWithRawResponse:
        return AsyncClientChatResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncClientChatResourceWithStreamingResponse:
        return AsyncClientChatResourceWithStreamingResponse(self)

    @cached_property
    def completions(self) -> AsyncClientChatCompletionsResource:
        return AsyncClientChatCompletionsResource(self._client)


class AsyncClientContextResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncClientContextResourceWithRawResponse:
        return AsyncClientContextResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(
        self,
    ) -> AsyncClientContextResourceWithStreamingResponse:
        return AsyncClientContextResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        urls: Sequence[str],
        cache_only: Union[bool, Omit] = omit,
        formats: Union[
            Sequence[Literal["markdown", "html", "links", "highlights"]], Omit
        ] = omit,
        highlights: Union[
            Union["ContextHighlightsInput", Mapping[str, object]], Omit
        ] = omit,
        if_modified_since: Union[str, Omit] = omit,
        markdown: Union[
            Union["ContextMarkdownOptionsInput", Mapping[str, object]], Omit
        ] = omit,
        max_age_seconds: Union[int, Omit] = omit,
        snapshot_as_of: Union[datetime, Omit] = omit,
        timeout_ms: Union[int, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "ContextResponseOutput":
        _body = ContextRequestInput.model_validate(
            _without_omitted(
                {
                    "cache_only": cache_only,
                    "formats": formats,
                    "highlights": highlights,
                    "if_modified_since": if_modified_since,
                    "markdown": markdown,
                    "max_age_seconds": max_age_seconds,
                    "snapshot_as_of": snapshot_as_of,
                    "timeout_ms": timeout_ms,
                    "urls": urls,
                }
            )
        )
        _body_data = _body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "ContextResponseOutput",
            await self._post(
                "/v1/context",
                cast_to=ContextResponseOutput,
                body=_body_data,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class AsyncClientContextualizedEmbeddingsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(
        self,
    ) -> AsyncClientContextualizedEmbeddingsResourceWithRawResponse:
        return AsyncClientContextualizedEmbeddingsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(
        self,
    ) -> AsyncClientContextualizedEmbeddingsResourceWithStreamingResponse:
        return AsyncClientContextualizedEmbeddingsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        input: Sequence[Sequence[str]],
        model: Literal["pplx-embed-context-v1-0.6b", "pplx-embed-context-v1-4b"],
        dimensions: Union[int, Omit] = omit,
        encoding_format: Union[Literal["base64_int8", "base64_binary"], Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "ContextualizedEmbeddingsResponseOutput":
        _body = ContextualizedEmbeddingsRequestInput.model_validate(
            _without_omitted(
                {
                    "dimensions": dimensions,
                    "encoding_format": encoding_format,
                    "input": input,
                    "model": model,
                }
            )
        )
        _body_data = _body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "ContextualizedEmbeddingsResponseOutput",
            await self._post(
                "/v1/contextualizedembeddings",
                cast_to=ContextualizedEmbeddingsResponseOutput,
                body=_body_data,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class AsyncClientDecisionsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncClientDecisionsResourceWithRawResponse:
        return AsyncClientDecisionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(
        self,
    ) -> AsyncClientDecisionsResourceWithStreamingResponse:
        return AsyncClientDecisionsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        model: str,
        questions: Mapping[str, Union["DecisionQuestionInput", Mapping[str, object]]],
        state: Union[str, dict[str, Any], Sequence[Any]],
        max_staleness: Union[int, Omit] = omit,
        mode: Union[Literal["web_grounding"], Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "DecisionsResponseOutput":
        _body = DecisionsRequestInput.model_validate(
            _without_omitted(
                {
                    "max_staleness": max_staleness,
                    "mode": mode,
                    "model": model,
                    "questions": questions,
                    "state": state,
                }
            )
        )
        _body_data = _body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "DecisionsResponseOutput",
            await self._post(
                "/v1/decisions",
                cast_to=DecisionsResponseOutput,
                body=_body_data,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class AsyncClientEmbeddingsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncClientEmbeddingsResourceWithRawResponse:
        return AsyncClientEmbeddingsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(
        self,
    ) -> AsyncClientEmbeddingsResourceWithStreamingResponse:
        return AsyncClientEmbeddingsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        input: Union[
            str,
            Sequence[str],
            Sequence[Sequence[str]],
            Sequence[
                Union["EmbeddingsRequestInputVariant4ItemInput", Mapping[str, object]]
            ],
        ],
        model: Literal[
            "pplx-embed-v1-0.6b",
            "pplx-embed-v1-4b",
            "pplx-embed-v2-context-9b",
            "pplx-embed-v2-context-0.6b",
        ],
        dimensions: Union[int, Omit] = omit,
        encoding_format: Union[Literal["base64_int8", "base64_binary"], Omit] = omit,
        input_type: Union[Literal["query", "document"], Omit] = omit,
        num_chunks: Union[Literal[1, 2, 4, 8, 16, 32], Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "EmbeddingsResponseOutput":
        _body = EmbeddingsRequestInput.model_validate(
            _without_omitted(
                {
                    "dimensions": dimensions,
                    "encoding_format": encoding_format,
                    "input": input,
                    "input_type": input_type,
                    "model": model,
                    "num_chunks": num_chunks,
                }
            )
        )
        _body_data = _body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "EmbeddingsResponseOutput",
            await self._post(
                "/v1/embeddings",
                cast_to=EmbeddingsResponseOutput,
                body=_body_data,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class AsyncClientFilesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncClientFilesResourceWithRawResponse:
        return AsyncClientFilesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncClientFilesResourceWithStreamingResponse:
        return AsyncClientFilesResourceWithStreamingResponse(self)

    async def content(
        self,
        file_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> AsyncBinaryAPIResponse:
        if file_id is None or (isinstance(file_id, str) and not str.__str__(file_id)):
            raise ValueError(
                "Expected a non-empty value for `file_id` but received " + repr(file_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers(
            {"Accept": "application/octet-stream"}
        )
        _result = cast(
            AsyncBinaryAPIResponse,
            await self._get(
                "/v1/files/{file_id}/content".format(file_id=_path_segment(file_id)),
                cast_to=AsyncBinaryAPIResponse,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    async def create(
        self,
        *,
        file: FileInput,
        purpose: Literal["batch"],
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "FileObjectOutput":
        _body = FileUploadInput.model_validate(
            _without_omitted({"file": file, "purpose": purpose})
        )
        _body_data = _body.model_dump(mode="python", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers(
            {
                "Content-Type": "multipart/form-data",
            }
        )
        _result = cast(
            "FileObjectOutput",
            await self._post(
                "/v1/files",
                cast_to=FileObjectOutput,
                files={
                    _k: _v for _k, _v in _body_data.items() if _k not in ("purpose",)
                },
                body={_k: _v for _k, _v in _body_data.items() if _k in ("purpose",)},
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    async def delete(
        self,
        file_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "FileDeletedOutput":
        if file_id is None or (isinstance(file_id, str) and not str.__str__(file_id)):
            raise ValueError(
                "Expected a non-empty value for `file_id` but received " + repr(file_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "FileDeletedOutput",
            await self._delete(
                "/v1/files/{file_id}".format(file_id=_path_segment(file_id)),
                cast_to=FileDeletedOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    async def list(
        self,
        *,
        after: Union[str, Omit] = omit,
        limit: Union[int, Omit] = omit,
        order: Union[Literal["asc", "desc"], Omit] = omit,
        purpose: Union["FilePurposeInput", Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "FileObjectListOutput":
        _query_parameters = _without_omitted(
            {"after": after, "limit": limit, "order": order, "purpose": purpose}
        )
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "FileObjectListOutput",
            await self._get(
                "/v1/files",
                cast_to=FileObjectListOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    async def retrieve(
        self,
        file_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "FileObjectOutput":
        if file_id is None or (isinstance(file_id, str) and not str.__str__(file_id)):
            raise ValueError(
                "Expected a non-empty value for `file_id` but received " + repr(file_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "FileObjectOutput",
            await self._get(
                "/v1/files/{file_id}".format(file_id=_path_segment(file_id)),
                cast_to=FileObjectOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class AsyncClientModelsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncClientModelsResourceWithRawResponse:
        return AsyncClientModelsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncClientModelsResourceWithStreamingResponse:
        return AsyncClientModelsResourceWithStreamingResponse(self)

    async def list(
        self,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "ModelListOutput":
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "ModelListOutput",
            await self._get(
                "/v1/models",
                cast_to=ModelListOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class AsyncClientMonitorsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncClientMonitorsResourceWithRawResponse:
        return AsyncClientMonitorsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(
        self,
    ) -> AsyncClientMonitorsResourceWithStreamingResponse:
        return AsyncClientMonitorsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        name: str,
        schedule: Union["MonitorScheduleRequestInput", Mapping[str, object]],
        targets: "MonitorTargetsInput",
        idempotency_key: Union[str, Omit] = omit,
        allow_backfill: Union[bool, Omit] = omit,
        goal: Union[str, Omit] = omit,
        metadata: Union[
            Union["MonitorMetadataInput", Mapping[str, object]], Omit
        ] = omit,
        webhook: Union[Union["MonitorWebhookRequestInput", None], Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "MonitorOutput":
        _body = CreateMonitorRequestInput.model_validate(
            _without_omitted(
                {
                    "allow_backfill": allow_backfill,
                    "goal": goal,
                    "metadata": metadata,
                    "name": name,
                    "schedule": schedule,
                    "targets": targets,
                    "webhook": webhook,
                }
            )
        )
        _body_data = _body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers(
            {"Idempotency-Key": idempotency_key}
        )
        _result = cast(
            "MonitorOutput",
            await self._post(
                "/v1/monitors",
                cast_to=MonitorOutput,
                body=_body_data,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    async def delete(
        self,
        monitor_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "DeleteMonitorResponseOutput":
        if monitor_id is None or (
            isinstance(monitor_id, str) and not str.__str__(monitor_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `monitor_id` but received "
                + repr(monitor_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "DeleteMonitorResponseOutput",
            await self._delete(
                "/v1/monitors/{monitor_id}".format(
                    monitor_id=_path_segment(monitor_id)
                ),
                cast_to=DeleteMonitorResponseOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    async def list(
        self,
        *,
        after: Union[str, Omit] = omit,
        limit: Union[int, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "MonitorListOutput":
        _query_parameters = _without_omitted({"after": after, "limit": limit})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "MonitorListOutput",
            await self._get(
                "/v1/monitors",
                cast_to=MonitorListOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    async def pause(
        self,
        monitor_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "MonitorOutput":
        if monitor_id is None or (
            isinstance(monitor_id, str) and not str.__str__(monitor_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `monitor_id` but received "
                + repr(monitor_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "MonitorOutput",
            await self._post(
                "/v1/monitors/{monitor_id}/pause".format(
                    monitor_id=_path_segment(monitor_id)
                ),
                cast_to=MonitorOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    async def resume(
        self,
        monitor_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "MonitorOutput":
        if monitor_id is None or (
            isinstance(monitor_id, str) and not str.__str__(monitor_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `monitor_id` but received "
                + repr(monitor_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "MonitorOutput",
            await self._post(
                "/v1/monitors/{monitor_id}/resume".format(
                    monitor_id=_path_segment(monitor_id)
                ),
                cast_to=MonitorOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    async def retrieve(
        self,
        monitor_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "MonitorOutput":
        if monitor_id is None or (
            isinstance(monitor_id, str) and not str.__str__(monitor_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `monitor_id` but received "
                + repr(monitor_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "MonitorOutput",
            await self._get(
                "/v1/monitors/{monitor_id}".format(
                    monitor_id=_path_segment(monitor_id)
                ),
                cast_to=MonitorOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    async def run(
        self,
        monitor_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "MonitorRunOutput":
        if monitor_id is None or (
            isinstance(monitor_id, str) and not str.__str__(monitor_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `monitor_id` but received "
                + repr(monitor_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "MonitorRunOutput",
            await self._post(
                "/v1/monitors/{monitor_id}/run".format(
                    monitor_id=_path_segment(monitor_id)
                ),
                cast_to=MonitorRunOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    async def update(
        self,
        monitor_id: str,
        *,
        goal: Union[Union[str, None], Omit] = omit,
        metadata: Union[Union[dict[str, str], None], Omit] = omit,
        name: Union[str, Omit] = omit,
        schedule: Union[
            Union["MonitorScheduleRequestInput", Mapping[str, object]], Omit
        ] = omit,
        targets: Union["MonitorTargetsInput", Omit] = omit,
        webhook: Union[Union["MonitorWebhookRequestInput", None], Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "MonitorOutput":
        if monitor_id is None or (
            isinstance(monitor_id, str) and not str.__str__(monitor_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `monitor_id` but received "
                + repr(monitor_id)
            )
        _body = UpdateMonitorRequestInput.model_validate(
            _without_omitted(
                {
                    "goal": goal,
                    "metadata": metadata,
                    "name": name,
                    "schedule": schedule,
                    "targets": targets,
                    "webhook": webhook,
                }
            )
        )
        _body_data = _body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "MonitorOutput",
            await self._patch(
                "/v1/monitors/{monitor_id}".format(
                    monitor_id=_path_segment(monitor_id)
                ),
                cast_to=MonitorOutput,
                body=_body_data,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    @cached_property
    def runs(self) -> AsyncClientMonitorsRunsResource:
        return AsyncClientMonitorsRunsResource(self._client)

    @cached_property
    def webhook(self) -> AsyncClientMonitorsWebhookResource:
        return AsyncClientMonitorsWebhookResource(self._client)


class AsyncClientResponsesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncClientResponsesResourceWithRawResponse:
        return AsyncClientResponsesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(
        self,
    ) -> AsyncClientResponsesResourceWithStreamingResponse:
        return AsyncClientResponsesResourceWithStreamingResponse(self)

    async def cancel(
        self,
        response_id: str,
        *,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "ResponsesCancelResponseOutput":
        if response_id is None or (
            isinstance(response_id, str) and not str.__str__(response_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `response_id` but received "
                + repr(response_id)
            )
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "ResponsesCancelResponseOutput",
            await self._post(
                "/v1/responses/{response_id}/cancel".format(
                    response_id=_path_segment(response_id)
                ),
                cast_to=ResponsesCancelResponseOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    @overload
    async def create(
        self,
        *,
        input: "InputInput",
        background: Union[Union[bool, None], Omit] = omit,
        effort: Union[str, Omit] = omit,
        instructions: Union[str, Omit] = omit,
        language_preference: Union[str, Omit] = omit,
        max_output_tokens: Union[int, Omit] = omit,
        max_steps: Union[int, Omit] = omit,
        model: Union[str, Omit] = omit,
        models: Union[Sequence[str], Omit] = omit,
        preset: Union[str, Omit] = omit,
        previous_response_id: Union[str, Omit] = omit,
        profile: Union["ProfileReferenceInput", Omit] = omit,
        prompt_cache_key: Union[str, Omit] = omit,
        prompt_cache_options: Union[
            Union["PromptCacheOptionsInput", Mapping[str, object]], Omit
        ] = omit,
        reasoning: Union[
            Union["ReasoningConfigInput", Mapping[str, object]], Omit
        ] = omit,
        response_format: Union[
            Union["ResponseFormatInput", Mapping[str, object]], Omit
        ] = omit,
        service_tier: Union[
            Literal["auto", "default", "flex", "priority", "fast"], Omit
        ] = omit,
        skills: Union[Sequence[Union["SkillInput", Mapping[str, object]]], Omit] = omit,
        step_budget_reminder: Union[bool, Omit] = omit,
        store: Union[bool, Omit] = omit,
        stream: Union[Literal[False], Omit] = omit,
        temperature: Union[float, Omit] = omit,
        tool_choice: Union["ToolChoiceInput", Omit] = omit,
        tools: Union[Sequence[Union["ToolInput", Mapping[str, object]]], Omit] = omit,
        top_p: Union[float, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> ResponsesResponseOutput: ...
    @overload
    async def create(
        self,
        *,
        input: "InputInput",
        background: Union[Union[bool, None], Omit] = omit,
        effort: Union[str, Omit] = omit,
        instructions: Union[str, Omit] = omit,
        language_preference: Union[str, Omit] = omit,
        max_output_tokens: Union[int, Omit] = omit,
        max_steps: Union[int, Omit] = omit,
        model: Union[str, Omit] = omit,
        models: Union[Sequence[str], Omit] = omit,
        preset: Union[str, Omit] = omit,
        previous_response_id: Union[str, Omit] = omit,
        profile: Union["ProfileReferenceInput", Omit] = omit,
        prompt_cache_key: Union[str, Omit] = omit,
        prompt_cache_options: Union[
            Union["PromptCacheOptionsInput", Mapping[str, object]], Omit
        ] = omit,
        reasoning: Union[
            Union["ReasoningConfigInput", Mapping[str, object]], Omit
        ] = omit,
        response_format: Union[
            Union["ResponseFormatInput", Mapping[str, object]], Omit
        ] = omit,
        service_tier: Union[
            Literal["auto", "default", "flex", "priority", "fast"], Omit
        ] = omit,
        skills: Union[Sequence[Union["SkillInput", Mapping[str, object]]], Omit] = omit,
        step_budget_reminder: Union[bool, Omit] = omit,
        store: Union[bool, Omit] = omit,
        stream: Literal[True],
        temperature: Union[float, Omit] = omit,
        tool_choice: Union["ToolChoiceInput", Omit] = omit,
        tools: Union[Sequence[Union["ToolInput", Mapping[str, object]]], Omit] = omit,
        top_p: Union[float, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> AsyncStream["ResponseStreamEventOutput"]: ...
    async def create(
        self,
        *,
        input: "InputInput",
        background: Union[Union[bool, None], Omit] = omit,
        effort: Union[str, Omit] = omit,
        instructions: Union[str, Omit] = omit,
        language_preference: Union[str, Omit] = omit,
        max_output_tokens: Union[int, Omit] = omit,
        max_steps: Union[int, Omit] = omit,
        model: Union[str, Omit] = omit,
        models: Union[Sequence[str], Omit] = omit,
        preset: Union[str, Omit] = omit,
        previous_response_id: Union[str, Omit] = omit,
        profile: Union["ProfileReferenceInput", Omit] = omit,
        prompt_cache_key: Union[str, Omit] = omit,
        prompt_cache_options: Union[
            Union["PromptCacheOptionsInput", Mapping[str, object]], Omit
        ] = omit,
        reasoning: Union[
            Union["ReasoningConfigInput", Mapping[str, object]], Omit
        ] = omit,
        response_format: Union[
            Union["ResponseFormatInput", Mapping[str, object]], Omit
        ] = omit,
        service_tier: Union[
            Literal["auto", "default", "flex", "priority", "fast"], Omit
        ] = omit,
        skills: Union[Sequence[Union["SkillInput", Mapping[str, object]]], Omit] = omit,
        step_budget_reminder: Union[bool, Omit] = omit,
        store: Union[bool, Omit] = omit,
        stream: Union[bool, Omit] = omit,
        temperature: Union[float, Omit] = omit,
        tool_choice: Union["ToolChoiceInput", Omit] = omit,
        tools: Union[Sequence[Union["ToolInput", Mapping[str, object]]], Omit] = omit,
        top_p: Union[float, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> Union["ResponsesResponseOutput", AsyncStream["ResponseStreamEventOutput"]]:
        "Deprecated parameters:\npreset: Use effort instead. If both are supplied, effort takes precedence when non-null."
        _body = ResponsesRequestInput.model_validate(
            _without_omitted(
                {
                    "background": background,
                    "effort": effort,
                    "input": input,
                    "instructions": instructions,
                    "language_preference": language_preference,
                    "max_output_tokens": max_output_tokens,
                    "max_steps": max_steps,
                    "model": model,
                    "models": models,
                    "preset": preset,
                    "previous_response_id": previous_response_id,
                    "profile": profile,
                    "prompt_cache_key": prompt_cache_key,
                    "prompt_cache_options": prompt_cache_options,
                    "reasoning": reasoning,
                    "response_format": response_format,
                    "service_tier": service_tier,
                    "skills": skills,
                    "step_budget_reminder": step_budget_reminder,
                    "store": store,
                    "stream": stream,
                    "temperature": temperature,
                    "tool_choice": tool_choice,
                    "tools": tools,
                    "top_p": top_p,
                }
            )
        )
        _body_data = _body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            Union["ResponsesResponseOutput", AsyncStream["ResponseStreamEventOutput"]],
            await self._post(
                "/v1/responses",
                cast_to=ResponsesResponseOutput,
                body=_body_data,
                stream=stream is True,
                stream_cls=AsyncStream["ResponseStreamEventOutput"],
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    @overload
    async def retrieve(
        self,
        response_id: str,
        *,
        format: Union[Literal["default", "short"], Omit] = omit,
        starting_after: Union[int, Omit] = omit,
        stream: Union[Literal[False], Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> ResponsesResponseOutput: ...
    @overload
    async def retrieve(
        self,
        response_id: str,
        *,
        format: Union[Literal["default", "short"], Omit] = omit,
        starting_after: int,
        stream: Literal[True],
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> AsyncStream["ResponseStreamEventOutput"]: ...
    @overload
    async def retrieve(
        self,
        response_id: str,
        *,
        format: Union[Literal["default", "short"], Omit] = omit,
        starting_after: int,
        stream: bool,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> Union["ResponsesResponseOutput", AsyncStream["ResponseStreamEventOutput"]]: ...
    async def retrieve(
        self,
        response_id: str,
        *,
        format: Union[Literal["default", "short"], Omit] = omit,
        starting_after: Union[int, Omit] = omit,
        stream: Union[bool, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> Union["ResponsesResponseOutput", AsyncStream["ResponseStreamEventOutput"]]:
        if response_id is None or (
            isinstance(response_id, str) and not str.__str__(response_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `response_id` but received "
                + repr(response_id)
            )
        if cast(object, stream) is None:
            stream = omit
        if (
            stream is not omit
            and cast(object, stream) is not True
            and cast(object, stream) is not False
        ):
            raise TypeError("stream must be a bool")
        _extra_query: dict[str, object] = {}
        for _key, _value in (extra_query or {}).items():
            if type(_key) is not str:
                raise TypeError("extra_query keys must be str")
            if _key not in ("format", "starting_after", "stream"):
                _extra_query[_key] = _value
        if starting_after is not omit and cast(object, starting_after) is not None:
            if (
                not isinstance(starting_after, int)
                or isinstance(starting_after, bool)
                or not 0 <= int.__index__(starting_after) <= 9007199254740991
            ):
                raise TypeError("starting_after must be a non-negative integer")
            starting_after = int.__index__(starting_after)
        if stream is True and (
            starting_after is omit or cast(object, starting_after) is None
        ):
            raise TypeError("stream=True requires starting_after")
        _query_parameters = _without_omitted(
            {"format": format, "starting_after": starting_after, "stream": stream}
        )
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            Union["ResponsesResponseOutput", AsyncStream["ResponseStreamEventOutput"]],
            await self._get(
                "/v1/responses/{response_id}".format(
                    response_id=_path_segment(response_id)
                ),
                cast_to=ResponsesResponseOutput,
                stream=stream is True,
                stream_cls=AsyncStream["ResponseStreamEventOutput"],
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={
                        **_extra_query,
                        **{
                            key: value
                            for key, value in _query_parameters.items()
                            if value is not None
                        },
                    },
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    @cached_property
    def files(self) -> AsyncClientResponsesFilesResource:
        return AsyncClientResponsesFilesResource(self._client)


class AsyncClientSearchResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncClientSearchResourceWithRawResponse:
        return AsyncClientSearchResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncClientSearchResourceWithStreamingResponse:
        return AsyncClientSearchResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        query: Union[str, Sequence[str]],
        country: Union[Union[str, None], Omit] = omit,
        display_server_time: Union[bool, Omit] = omit,
        last_updated_after_filter: Union[Union[str, None], Omit] = omit,
        last_updated_before_filter: Union[Union[str, None], Omit] = omit,
        latitude: Union[float, Omit] = omit,
        longitude: Union[float, Omit] = omit,
        max_results: Union[int, Omit] = omit,
        max_tokens: Union[int, Omit] = omit,
        max_tokens_per_page: Union[int, Omit] = omit,
        search_after_date_filter: Union[Union[str, None], Omit] = omit,
        search_before_date_filter: Union[Union[str, None], Omit] = omit,
        search_context_size: Union[
            Literal["low", "medium", "high", "full"], Omit
        ] = omit,
        search_domain_filter: Union[Union[Sequence[str], None], Omit] = omit,
        search_language_filter: Union[Union[Sequence[str], None], Omit] = omit,
        search_mode: Union[Union[Literal["web", "academic", "sec"], None], Omit] = omit,
        search_recency_filter: Union[
            Union[Literal["hour", "day", "week", "month", "year"], None], Omit
        ] = omit,
        search_type: Union[Union[Literal["web", "fast", "people"], None], Omit] = omit,
        snapshot_as_of: Union[datetime, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "ApiSearchResponseOutput":
        _body = ApiSearchRequestInput.model_validate(
            _without_omitted(
                {
                    "country": country,
                    "display_server_time": display_server_time,
                    "last_updated_after_filter": last_updated_after_filter,
                    "last_updated_before_filter": last_updated_before_filter,
                    "latitude": latitude,
                    "longitude": longitude,
                    "max_results": max_results,
                    "max_tokens": max_tokens,
                    "max_tokens_per_page": max_tokens_per_page,
                    "query": query,
                    "search_after_date_filter": search_after_date_filter,
                    "search_before_date_filter": search_before_date_filter,
                    "search_context_size": search_context_size,
                    "search_domain_filter": search_domain_filter,
                    "search_language_filter": search_language_filter,
                    "search_mode": search_mode,
                    "search_recency_filter": search_recency_filter,
                    "search_type": search_type,
                    "snapshot_as_of": snapshot_as_of,
                }
            )
        )
        _body_data = _body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "ApiSearchResponseOutput",
            await self._post(
                "/search",
                cast_to=ApiSearchResponseOutput,
                body=_body_data,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result


class AsyncClientSkillsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncClientSkillsResourceWithRawResponse:
        return AsyncClientSkillsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncClientSkillsResourceWithStreamingResponse:
        return AsyncClientSkillsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        file: FileInput,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "ManagedSkillOutput":
        _body = SkillBundleInput.model_validate(_without_omitted({"file": file}))
        _body_data = _body.model_dump(mode="python", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({})
        _header_parameters = _without_omitted_headers(
            {
                "Content-Type": "multipart/form-data",
            }
        )
        _result = cast(
            "ManagedSkillOutput",
            await self._post(
                "/v1/skills",
                cast_to=ManagedSkillOutput,
                files=_body_data,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    async def delete(
        self,
        skill_id: str,
        *,
        expected_revision: str,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> None:
        if skill_id is None or (
            isinstance(skill_id, str) and not str.__str__(skill_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `skill_id` but received "
                + repr(skill_id)
            )
        _query_parameters = _without_omitted({"expected_revision": expected_revision})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            None,
            await self._delete(
                "/v1/skills/{skill_id}".format(skill_id=_path_segment(skill_id)),
                cast_to=NoneType,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    async def download(
        self,
        skill_id: str,
        *,
        revision: Union[str, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "SkillDownloadOutput":
        if skill_id is None or (
            isinstance(skill_id, str) and not str.__str__(skill_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `skill_id` but received "
                + repr(skill_id)
            )
        _query_parameters = _without_omitted({"revision": revision})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "SkillDownloadOutput",
            await self._get(
                "/v1/skills/{skill_id}/download".format(
                    skill_id=_path_segment(skill_id)
                ),
                cast_to=SkillDownloadOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    async def list(
        self,
        *,
        limit: Union[int, Omit] = omit,
        page_token: Union[str, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "SkillListOutput":
        _query_parameters = _without_omitted({"limit": limit, "page_token": page_token})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "SkillListOutput",
            await self._get(
                "/v1/skills",
                cast_to=SkillListOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    async def retrieve(
        self,
        skill_id: str,
        *,
        revision: Union[str, Omit] = omit,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "ManagedSkillOutput":
        if skill_id is None or (
            isinstance(skill_id, str) and not str.__str__(skill_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `skill_id` but received "
                + repr(skill_id)
            )
        _query_parameters = _without_omitted({"revision": revision})
        _header_parameters = _without_omitted_headers({})
        _result = cast(
            "ManagedSkillOutput",
            await self._get(
                "/v1/skills/{skill_id}".format(skill_id=_path_segment(skill_id)),
                cast_to=ManagedSkillOutput,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    async def update(
        self,
        skill_id: str,
        *,
        expected_revision: str,
        file: FileInput,
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
    ) -> "ManagedSkillOutput":
        if skill_id is None or (
            isinstance(skill_id, str) and not str.__str__(skill_id)
        ):
            raise ValueError(
                "Expected a non-empty value for `skill_id` but received "
                + repr(skill_id)
            )
        _body = SkillBundleInput.model_validate(_without_omitted({"file": file}))
        _body_data = _body.model_dump(mode="python", by_alias=True, exclude_unset=True)
        _query_parameters = _without_omitted({"expected_revision": expected_revision})
        _header_parameters = _without_omitted_headers(
            {
                "Content-Type": "multipart/form-data",
            }
        )
        _result = cast(
            "ManagedSkillOutput",
            await self._put(
                "/v1/skills/{skill_id}".format(skill_id=_path_segment(skill_id)),
                cast_to=ManagedSkillOutput,
                files=_body_data,
                options=make_request_options(
                    extra_headers={**_header_parameters, **(extra_headers or {})},
                    extra_query={**_query_parameters, **(extra_query or {})},
                    extra_body=extra_body,
                    timeout=timeout,
                ),
            ),
        )
        return _result

    @cached_property
    def revisions(self) -> AsyncClientSkillsRevisionsResource:
        return AsyncClientSkillsRevisionsResource(self._client)


class AsyncClientAsyncChatCompletionsResourceWithRawResponse:
    def __init__(self, resource: AsyncClientAsyncChatCompletionsResource) -> None:
        self._resource = resource
        self.create = async_to_raw_response_wrapper(resource, "create")
        self.get = async_to_raw_response_wrapper(resource, "get")
        self.list = async_to_raw_response_wrapper(resource, "list")


class AsyncClientAsyncChatCompletionsResourceWithStreamingResponse:
    def __init__(self, resource: AsyncClientAsyncChatCompletionsResource) -> None:
        self._resource = resource
        self.create = async_to_streamed_response_wrapper(resource, "create")
        self.get = async_to_streamed_response_wrapper(resource, "get")
        self.list = async_to_streamed_response_wrapper(resource, "list")


class AsyncClientAsyncChatResourceWithRawResponse:
    def __init__(self, resource: AsyncClientAsyncChatResource) -> None:
        self._resource = resource

    @cached_property
    def completions(self) -> AsyncClientAsyncChatCompletionsResourceWithRawResponse:
        return AsyncClientAsyncChatCompletionsResourceWithRawResponse(
            self._resource.completions
        )


class AsyncClientAsyncChatResourceWithStreamingResponse:
    def __init__(self, resource: AsyncClientAsyncChatResource) -> None:
        self._resource = resource

    @cached_property
    def completions(
        self,
    ) -> AsyncClientAsyncChatCompletionsResourceWithStreamingResponse:
        return AsyncClientAsyncChatCompletionsResourceWithStreamingResponse(
            self._resource.completions
        )


class AsyncClientBrowserSessionsResourceWithRawResponse:
    def __init__(self, resource: AsyncClientBrowserSessionsResource) -> None:
        self._resource = resource
        self.create = async_to_raw_response_wrapper(resource, "create")
        self.delete = async_to_raw_response_wrapper(resource, "delete")


class AsyncClientBrowserSessionsResourceWithStreamingResponse:
    def __init__(self, resource: AsyncClientBrowserSessionsResource) -> None:
        self._resource = resource
        self.create = async_to_streamed_response_wrapper(resource, "create")
        self.delete = async_to_streamed_response_wrapper(resource, "delete")


class AsyncClientChatCompletionsResourceWithRawResponse:
    def __init__(self, resource: AsyncClientChatCompletionsResource) -> None:
        self._resource = resource
        self.create = async_to_raw_response_wrapper(resource, "create")


class AsyncClientChatCompletionsResourceWithStreamingResponse:
    def __init__(self, resource: AsyncClientChatCompletionsResource) -> None:
        self._resource = resource
        self.create = async_to_streamed_response_wrapper(resource, "create")


class AsyncClientMonitorsRunsResourceWithRawResponse:
    def __init__(self, resource: AsyncClientMonitorsRunsResource) -> None:
        self._resource = resource
        self.list = async_to_raw_response_wrapper(resource, "list")
        self.retrieve = async_to_raw_response_wrapper(resource, "retrieve")


class AsyncClientMonitorsRunsResourceWithStreamingResponse:
    def __init__(self, resource: AsyncClientMonitorsRunsResource) -> None:
        self._resource = resource
        self.list = async_to_streamed_response_wrapper(resource, "list")
        self.retrieve = async_to_streamed_response_wrapper(resource, "retrieve")


class AsyncClientMonitorsWebhookResourceWithRawResponse:
    def __init__(self, resource: AsyncClientMonitorsWebhookResource) -> None:
        self._resource = resource
        self.test = async_to_raw_response_wrapper(resource, "test")


class AsyncClientMonitorsWebhookResourceWithStreamingResponse:
    def __init__(self, resource: AsyncClientMonitorsWebhookResource) -> None:
        self._resource = resource
        self.test = async_to_streamed_response_wrapper(resource, "test")


class AsyncClientResponsesFilesResourceWithRawResponse:
    def __init__(self, resource: AsyncClientResponsesFilesResource) -> None:
        self._resource = resource
        self.content = async_to_raw_response_wrapper(resource, "content")
        self.list = async_to_raw_response_wrapper(resource, "list")


class AsyncClientResponsesFilesResourceWithStreamingResponse:
    def __init__(self, resource: AsyncClientResponsesFilesResource) -> None:
        self._resource = resource
        self.content = async_to_streamed_response_wrapper(resource, "content")
        self.list = async_to_streamed_response_wrapper(resource, "list")


class AsyncClientSkillsRevisionsResourceWithRawResponse:
    def __init__(self, resource: AsyncClientSkillsRevisionsResource) -> None:
        self._resource = resource
        self.list = async_to_raw_response_wrapper(resource, "list")


class AsyncClientSkillsRevisionsResourceWithStreamingResponse:
    def __init__(self, resource: AsyncClientSkillsRevisionsResource) -> None:
        self._resource = resource
        self.list = async_to_streamed_response_wrapper(resource, "list")


class AsyncClientAsyncResourceWithRawResponse:
    def __init__(self, resource: AsyncClientAsyncResource) -> None:
        self._resource = resource

    @cached_property
    def chat(self) -> AsyncClientAsyncChatResourceWithRawResponse:
        return AsyncClientAsyncChatResourceWithRawResponse(self._resource.chat)


class AsyncClientAsyncResourceWithStreamingResponse:
    def __init__(self, resource: AsyncClientAsyncResource) -> None:
        self._resource = resource

    @cached_property
    def chat(self) -> AsyncClientAsyncChatResourceWithStreamingResponse:
        return AsyncClientAsyncChatResourceWithStreamingResponse(self._resource.chat)


class AsyncClientBatchesResourceWithRawResponse:
    def __init__(self, resource: AsyncClientBatchesResource) -> None:
        self._resource = resource
        self.cancel = async_to_raw_response_wrapper(resource, "cancel")
        self.create = async_to_raw_response_wrapper(resource, "create")
        self.list = async_to_raw_response_wrapper(resource, "list")
        self.retrieve = async_to_raw_response_wrapper(resource, "retrieve")


class AsyncClientBatchesResourceWithStreamingResponse:
    def __init__(self, resource: AsyncClientBatchesResource) -> None:
        self._resource = resource
        self.cancel = async_to_streamed_response_wrapper(resource, "cancel")
        self.create = async_to_streamed_response_wrapper(resource, "create")
        self.list = async_to_streamed_response_wrapper(resource, "list")
        self.retrieve = async_to_streamed_response_wrapper(resource, "retrieve")


class AsyncClientBrowserResourceWithRawResponse:
    def __init__(self, resource: AsyncClientBrowserResource) -> None:
        self._resource = resource

    @cached_property
    def sessions(self) -> AsyncClientBrowserSessionsResourceWithRawResponse:
        return AsyncClientBrowserSessionsResourceWithRawResponse(
            self._resource.sessions
        )


class AsyncClientBrowserResourceWithStreamingResponse:
    def __init__(self, resource: AsyncClientBrowserResource) -> None:
        self._resource = resource

    @cached_property
    def sessions(self) -> AsyncClientBrowserSessionsResourceWithStreamingResponse:
        return AsyncClientBrowserSessionsResourceWithStreamingResponse(
            self._resource.sessions
        )


class AsyncClientChatResourceWithRawResponse:
    def __init__(self, resource: AsyncClientChatResource) -> None:
        self._resource = resource

    @cached_property
    def completions(self) -> AsyncClientChatCompletionsResourceWithRawResponse:
        return AsyncClientChatCompletionsResourceWithRawResponse(
            self._resource.completions
        )


class AsyncClientChatResourceWithStreamingResponse:
    def __init__(self, resource: AsyncClientChatResource) -> None:
        self._resource = resource

    @cached_property
    def completions(self) -> AsyncClientChatCompletionsResourceWithStreamingResponse:
        return AsyncClientChatCompletionsResourceWithStreamingResponse(
            self._resource.completions
        )


class AsyncClientContextResourceWithRawResponse:
    def __init__(self, resource: AsyncClientContextResource) -> None:
        self._resource = resource
        self.create = async_to_raw_response_wrapper(resource, "create")


class AsyncClientContextResourceWithStreamingResponse:
    def __init__(self, resource: AsyncClientContextResource) -> None:
        self._resource = resource
        self.create = async_to_streamed_response_wrapper(resource, "create")


class AsyncClientContextualizedEmbeddingsResourceWithRawResponse:
    def __init__(self, resource: AsyncClientContextualizedEmbeddingsResource) -> None:
        self._resource = resource
        self.create = async_to_raw_response_wrapper(resource, "create")


class AsyncClientContextualizedEmbeddingsResourceWithStreamingResponse:
    def __init__(self, resource: AsyncClientContextualizedEmbeddingsResource) -> None:
        self._resource = resource
        self.create = async_to_streamed_response_wrapper(resource, "create")


class AsyncClientDecisionsResourceWithRawResponse:
    def __init__(self, resource: AsyncClientDecisionsResource) -> None:
        self._resource = resource
        self.create = async_to_raw_response_wrapper(resource, "create")


class AsyncClientDecisionsResourceWithStreamingResponse:
    def __init__(self, resource: AsyncClientDecisionsResource) -> None:
        self._resource = resource
        self.create = async_to_streamed_response_wrapper(resource, "create")


class AsyncClientEmbeddingsResourceWithRawResponse:
    def __init__(self, resource: AsyncClientEmbeddingsResource) -> None:
        self._resource = resource
        self.create = async_to_raw_response_wrapper(resource, "create")


class AsyncClientEmbeddingsResourceWithStreamingResponse:
    def __init__(self, resource: AsyncClientEmbeddingsResource) -> None:
        self._resource = resource
        self.create = async_to_streamed_response_wrapper(resource, "create")


class AsyncClientFilesResourceWithRawResponse:
    def __init__(self, resource: AsyncClientFilesResource) -> None:
        self._resource = resource
        self.content = async_to_raw_response_wrapper(resource, "content")
        self.create = async_to_raw_response_wrapper(resource, "create")
        self.delete = async_to_raw_response_wrapper(resource, "delete")
        self.list = async_to_raw_response_wrapper(resource, "list")
        self.retrieve = async_to_raw_response_wrapper(resource, "retrieve")


class AsyncClientFilesResourceWithStreamingResponse:
    def __init__(self, resource: AsyncClientFilesResource) -> None:
        self._resource = resource
        self.content = async_to_streamed_response_wrapper(resource, "content")
        self.create = async_to_streamed_response_wrapper(resource, "create")
        self.delete = async_to_streamed_response_wrapper(resource, "delete")
        self.list = async_to_streamed_response_wrapper(resource, "list")
        self.retrieve = async_to_streamed_response_wrapper(resource, "retrieve")


class AsyncClientModelsResourceWithRawResponse:
    def __init__(self, resource: AsyncClientModelsResource) -> None:
        self._resource = resource
        self.list = async_to_raw_response_wrapper(resource, "list")


class AsyncClientModelsResourceWithStreamingResponse:
    def __init__(self, resource: AsyncClientModelsResource) -> None:
        self._resource = resource
        self.list = async_to_streamed_response_wrapper(resource, "list")


class AsyncClientMonitorsResourceWithRawResponse:
    def __init__(self, resource: AsyncClientMonitorsResource) -> None:
        self._resource = resource
        self.create = async_to_raw_response_wrapper(resource, "create")
        self.delete = async_to_raw_response_wrapper(resource, "delete")
        self.list = async_to_raw_response_wrapper(resource, "list")
        self.pause = async_to_raw_response_wrapper(resource, "pause")
        self.resume = async_to_raw_response_wrapper(resource, "resume")
        self.retrieve = async_to_raw_response_wrapper(resource, "retrieve")
        self.run = async_to_raw_response_wrapper(resource, "run")
        self.update = async_to_raw_response_wrapper(resource, "update")

    @cached_property
    def runs(self) -> AsyncClientMonitorsRunsResourceWithRawResponse:
        return AsyncClientMonitorsRunsResourceWithRawResponse(self._resource.runs)

    @cached_property
    def webhook(self) -> AsyncClientMonitorsWebhookResourceWithRawResponse:
        return AsyncClientMonitorsWebhookResourceWithRawResponse(self._resource.webhook)


class AsyncClientMonitorsResourceWithStreamingResponse:
    def __init__(self, resource: AsyncClientMonitorsResource) -> None:
        self._resource = resource
        self.create = async_to_streamed_response_wrapper(resource, "create")
        self.delete = async_to_streamed_response_wrapper(resource, "delete")
        self.list = async_to_streamed_response_wrapper(resource, "list")
        self.pause = async_to_streamed_response_wrapper(resource, "pause")
        self.resume = async_to_streamed_response_wrapper(resource, "resume")
        self.retrieve = async_to_streamed_response_wrapper(resource, "retrieve")
        self.run = async_to_streamed_response_wrapper(resource, "run")
        self.update = async_to_streamed_response_wrapper(resource, "update")

    @cached_property
    def runs(self) -> AsyncClientMonitorsRunsResourceWithStreamingResponse:
        return AsyncClientMonitorsRunsResourceWithStreamingResponse(self._resource.runs)

    @cached_property
    def webhook(self) -> AsyncClientMonitorsWebhookResourceWithStreamingResponse:
        return AsyncClientMonitorsWebhookResourceWithStreamingResponse(
            self._resource.webhook
        )


class AsyncClientResponsesResourceWithRawResponse:
    def __init__(self, resource: AsyncClientResponsesResource) -> None:
        self._resource = resource
        self.cancel = async_to_raw_response_wrapper(resource, "cancel")
        self.create = async_to_raw_response_wrapper(resource, "create")
        self.retrieve = async_to_raw_response_wrapper(resource, "retrieve")

    @cached_property
    def files(self) -> AsyncClientResponsesFilesResourceWithRawResponse:
        return AsyncClientResponsesFilesResourceWithRawResponse(self._resource.files)


class AsyncClientResponsesResourceWithStreamingResponse:
    def __init__(self, resource: AsyncClientResponsesResource) -> None:
        self._resource = resource
        self.cancel = async_to_streamed_response_wrapper(resource, "cancel")
        self.create = async_to_streamed_response_wrapper(resource, "create")
        self.retrieve = async_to_streamed_response_wrapper(resource, "retrieve")

    @cached_property
    def files(self) -> AsyncClientResponsesFilesResourceWithStreamingResponse:
        return AsyncClientResponsesFilesResourceWithStreamingResponse(
            self._resource.files
        )


class AsyncClientSearchResourceWithRawResponse:
    def __init__(self, resource: AsyncClientSearchResource) -> None:
        self._resource = resource
        self.create = async_to_raw_response_wrapper(resource, "create")


class AsyncClientSearchResourceWithStreamingResponse:
    def __init__(self, resource: AsyncClientSearchResource) -> None:
        self._resource = resource
        self.create = async_to_streamed_response_wrapper(resource, "create")


class AsyncClientSkillsResourceWithRawResponse:
    def __init__(self, resource: AsyncClientSkillsResource) -> None:
        self._resource = resource
        self.create = async_to_raw_response_wrapper(resource, "create")
        self.delete = async_to_raw_response_wrapper(resource, "delete")
        self.download = async_to_raw_response_wrapper(resource, "download")
        self.list = async_to_raw_response_wrapper(resource, "list")
        self.retrieve = async_to_raw_response_wrapper(resource, "retrieve")
        self.update = async_to_raw_response_wrapper(resource, "update")

    @cached_property
    def revisions(self) -> AsyncClientSkillsRevisionsResourceWithRawResponse:
        return AsyncClientSkillsRevisionsResourceWithRawResponse(
            self._resource.revisions
        )


class AsyncClientSkillsResourceWithStreamingResponse:
    def __init__(self, resource: AsyncClientSkillsResource) -> None:
        self._resource = resource
        self.create = async_to_streamed_response_wrapper(resource, "create")
        self.delete = async_to_streamed_response_wrapper(resource, "delete")
        self.download = async_to_streamed_response_wrapper(resource, "download")
        self.list = async_to_streamed_response_wrapper(resource, "list")
        self.retrieve = async_to_streamed_response_wrapper(resource, "retrieve")
        self.update = async_to_streamed_response_wrapper(resource, "update")

    @cached_property
    def revisions(self) -> AsyncClientSkillsRevisionsResourceWithStreamingResponse:
        return AsyncClientSkillsRevisionsResourceWithStreamingResponse(
            self._resource.revisions
        )


class AsyncPerplexitySdk(AsyncAPIResource):
    @cached_property
    def async_(self) -> AsyncClientAsyncResource:
        return AsyncClientAsyncResource(self._client)

    @cached_property
    def batches(self) -> AsyncClientBatchesResource:
        return AsyncClientBatchesResource(self._client)

    @cached_property
    def browser(self) -> AsyncClientBrowserResource:
        return AsyncClientBrowserResource(self._client)

    @cached_property
    def chat(self) -> AsyncClientChatResource:
        return AsyncClientChatResource(self._client)

    @cached_property
    def context(self) -> AsyncClientContextResource:
        return AsyncClientContextResource(self._client)

    @cached_property
    def contextualized_embeddings(self) -> AsyncClientContextualizedEmbeddingsResource:
        return AsyncClientContextualizedEmbeddingsResource(self._client)

    @cached_property
    def decisions(self) -> AsyncClientDecisionsResource:
        return AsyncClientDecisionsResource(self._client)

    @cached_property
    def embeddings(self) -> AsyncClientEmbeddingsResource:
        return AsyncClientEmbeddingsResource(self._client)

    @cached_property
    def files(self) -> AsyncClientFilesResource:
        return AsyncClientFilesResource(self._client)

    @cached_property
    def models(self) -> AsyncClientModelsResource:
        return AsyncClientModelsResource(self._client)

    @cached_property
    def monitors(self) -> AsyncClientMonitorsResource:
        return AsyncClientMonitorsResource(self._client)

    @cached_property
    def responses(self) -> AsyncClientResponsesResource:
        return AsyncClientResponsesResource(self._client)

    @cached_property
    def search(self) -> AsyncClientSearchResource:
        return AsyncClientSearchResource(self._client)

    @cached_property
    def skills(self) -> AsyncClientSkillsResource:
        return AsyncClientSkillsResource(self._client)
