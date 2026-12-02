//! Bind the deployed diagnostic and its Python consumer to this operation.
use vstd::prelude::*;

verus! {
pub fn inputs() -> (&'static str, &'static str, &'static str) {
    (
        include_str!("../../scripts/check_aa_b.py"),
        include_str!("../../tests/check_aa_b_result.py"),
        include_str!("../../.config/mise/conf.d/research.toml"),
    )
}
}
