---
title: "Tóm tắt"
source: content/G25-incidence-geometry-and-buildings/03-projective-space-axioms/summary.md
source_hash: "985e1d69"
translator: agent
reviewed_by: ""
---

- Một không gian xạ ảnh tổng hợp có các điểm và các đường thẳng với ba tiên đề. Hai điểm khác nhau nằm trên đúng một đường thẳng. Một đường thẳng cắt hai cạnh của một tam giác, không tại đỉnh chung của hai cạnh đó, thì cắt cạnh thứ ba. Mỗi đường thẳng có ít nhất ba điểm (@def:vebl-space, @lem:vebl-triangle). Các không gian con có số chiều $1$ và $2$ của một không gian vectơ cho một không gian như vậy (@prop:vebl-linear).
- Nếu $U$ là một không gian con khác rỗng và $P$ là một điểm nằm ngoài $U$, thì $\langle U, P \rangle$ là hợp của các đường thẳng từ $P$ đến các điểm của $U$ (@lem:vebl-join). Vậy các cơ sở có tính chất như trong đại số tuyến tính, và mỗi không gian con có một số chiều (@thm:vebl-basis).
- Với các không gian con có số chiều hữu hạn, $\dim U + \dim W = \dim \langle U, W \rangle + \dim (U \cap W)$, trong đó tập rỗng có số chiều $-1$ (@thm:vebl-dimension-formula). Mỗi đường thẳng cắt mỗi siêu phẳng (@prop:vebl-hyperplane).
- Trong một không gian có số chiều ít nhất là $3$, hình Desargues luôn khép kín, kể cả với hai tam giác trong một mặt phẳng (@thm:vebl-desargues). Vậy một mặt phẳng là một phần của một không gian như vậy khi và chỉ khi nó là một mặt phẳng trên một vành chia (@cor:vebl-embedding).
- Trong một không gian có số chiều ít nhất là $3$, mọi phép cộng tuyến có tâm có thể có đều tồn tại (@thm:vebl-central).
- Mỗi không gian xạ ảnh tổng hợp có số chiều ít nhất là $3$, hữu hạn hay vô hạn, là $\mathbf{P}(V)$ với một không gian vectơ phải $V$ trên một vành chia, và không gian đó xác định vành này (@thm:vebl-veblen-young). Các không gian hữu hạn là các không gian $\mathbf{P}^d(\mathbb{F}_q)$ (@cor:vebl-finite).
- $\mathbb{F}_q^n$ là hợp của các không gian con có số chiều $m$ chỉ có chung $0$ khi và chỉ khi $m$ chia hết $n$ (@thm:vebl-spread).
- $35$ đường thẳng của $\mathbf{P}^3(\mathbb{F}_2)$ chia thành bảy khung trải, mỗi khung trải gồm năm đường thẳng, và điều này giải câu đố về mười lăm nữ sinh (@ex:vebl-kirkman).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{P}$ | một không gian xạ ảnh tổng hợp | @sec:vebl-axioms |
| $AB$ | đường thẳng qua các điểm $A$ và $B$ | @sec:vebl-axioms |
| $\mathbf{P}(V)$ | không gian của các không gian con có số chiều $1$ của $V$ | @sec:vebl-axioms |
| $\langle S \rangle$ | không gian con nhỏ nhất chứa $S$ | @sec:vebl-dimension |
| $\dim U$ | số chiều, bằng số điểm trong một cơ sở trừ đi một | @sec:vebl-dimension |
| $\Gamma(C, H)$ | các phép cộng tuyến cố định mỗi điểm của $H$ và mỗi đường thẳng qua $C$ | @sec:vebl-central |
| $T$, $T_C$ | các phép elation với trục $H$, và các phép elation với tâm $C$, mỗi tập cùng với $1$ | @sec:vebl-veblen-young |
| $T_k$ | hợp của các nhóm $T_C$ với $C$ nằm trên đường thẳng $k$ | @sec:vebl-veblen-young |
| $K$ | các tự đồng cấu của $T$ biến mỗi $T_C$ vào chính nó | @sec:vebl-veblen-young |
