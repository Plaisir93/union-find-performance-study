"""Union-Find implementations and benchmark registry."""

from .basic import UFNaive
from .union_by_rank import UFRank
from .path_compression import UFCompress
from .optimized import UFBoth

UF_VERSIONS = {
    "none": UFNaive,
    "rank": UFRank,
    "compress": UFCompress,
    "both": UFBoth,
}
