class ATKT_CORE(nn.Module):
    def __init__(
        self,
        num_c,
        num_q,
        skill_dim=64,
        answer_dim=32,
        hidden_dim=64,
        attention_dim=80,
        dropout=0.2,
        fusion_mode="sum",
        emb_type="qid",
        **kwargs
    ):
        super().__init__()

        # ATKT interaction encoder
        # CORE question branch
        # CORE knowledge-state branch
        # Counterfactual fusion
        # Debiased prediction
