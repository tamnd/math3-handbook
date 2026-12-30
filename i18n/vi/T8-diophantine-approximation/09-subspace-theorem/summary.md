---
title: "Tóm tắt"
source: content/T8-diophantine-approximation/09-subspace-theorem/summary.md
source_hash: "4b595802"
translator: agent
reviewed_by: ""
---

- Với các dạng độc lập có hệ số đại số, các điểm nguyên khác không với $\lvert L_1(x)\cdots L_n(x)\rvert < \lvert x\rvert^{-\delta}$ nằm trong hữu hạn không gian con thực sự (@thm:dsub-subspace). Ta chứng minh điều này với $n = 2$ và $n = 3$.
- Nó cho thấy các số mũ của định lý Dirichlet là các số mũ tốt nhất đối với các điểm đại số (@cor:dsub-simultaneous, @cor:dsub-linear-form).
- Tích của các cực tiểu của $\Pi_c(Q)$ có cận ở cả hai phía (@eq:dsub-product), và định lý suy ra từ dạng tham số của nó (@prop:dsub-reduction).
- Đa thức phụ trợ triệt tiêu trên các mặt phẳng của $n - 1$ cực tiểu đầu tiên (@lem:dsub-vanishing). Các mặt phẳng này cố định hoặc có độ cao lớn (@prop:dsub-dichotomy), và bổ đề Roth cho các siêu phẳng chặn cấp triệt tiêu (@thm:dsub-roth-lemma).
- Vậy mặt phẳng của $n - 1$ cực tiểu đầu tiên chỉ nhận hữu hạn giá trị (@thm:dsub-penultimate). Bổ đề Davenport và tính đối ngẫu cho trường hợp $n = 3$ (@thm:dsub-three).
- Các phương trình dạng norm với ba biến có hữu hạn nghiệm khi bậc ít nhất là $5$, nếu ba dạng bất kỳ trong các dạng liên hợp đều độc lập (@cor:dsub-norm-form). Các số vô tỉ có những khối chữ số dài lặp lại ở gần đầu là siêu việt (@prop:dsub-repetitions).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Pi_c(Q)$ | vật lồi có tham số $\lvert L_i(x)\rvert \leq Q^{c_i}$ | @sec:dsub-parametric |
| $\lambda_i(Q)$ | các cực tiểu liên tiếp của $\Pi_c(Q)$ đối với $\mathbb{Z}^n$ | @sec:dsub-parametric |
| $H(S)$ | độ cao của một không gian con hữu tỉ $S$, tức là đối thể tích của $S \cap \mathbb{Z}^n$ | @sec:dsub-heights |
| $\mathcal{O}_S$ | vành các $x \in K$ với $\lvert x\rvert_v \leq 1$ với mọi chỗ $v \notin S$ | @sec:dsub-general |
