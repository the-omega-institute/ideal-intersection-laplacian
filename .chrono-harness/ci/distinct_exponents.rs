//! Bind the deployed diagnostic and its Python consumer to this operation.
use vstd::prelude::*;

verus! {
pub fn inputs() -> (&'static str, &'static str, &'static str) {
    (
        include_str!("../../scripts/check_fully_distinct.py"),
        include_str!("../../tests/check_fully_distinct_result.py"),
        include_str!("../../.config/mise/conf.d/research.toml"),
    )
}
}
