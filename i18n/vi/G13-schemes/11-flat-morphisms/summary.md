---
title: "Tóm tắt"
source: content/G13-schemes/11-flat-morphisms/summary.md
source_hash: "a44deaeb"
translator: agent
reviewed_by: ""
---

- Một cấu xạ là phẳng nếu mọi vành địa phương của nó phẳng trên các vành địa phương của đáy. Các cấu xạ phẳng ổn định qua phép hợp thành và phép đổi cơ sở (@prop:flm-permanence).
- Xét một lược đồ Noether địa phương trên một đường cong chính quy. Nó là phẳng khi và chỉ khi mọi iđêan nguyên tố liên kết của các tập mở afin của nó nằm trên điểm tổng quát. Vậy không có thành phần nào và không có điểm nhúng nào nằm trong một thớ (@prop:flm-curve).
- Với một cấu xạ phẳng, ta có $\dim\mathcal{O}_{X,x} = \dim\mathcal{O}_{S,s} + \dim\mathcal{O}_{X_s,x}$ (@thm:flm-dimension). Với các lược đồ bất khả quy trên một trường, mọi thớ khác rỗng có số chiều $\dim X - \dim S$ (@cor:flm-equal-dimension).
- Một cấu xạ kiểu hữu hạn đến một lược đồ Noether nguyên là phẳng trên một tập mở khác rỗng (@cor:flm-generic-flat).
- Một cấu xạ phẳng kiểu hữu hạn địa phương trên một lược đồ Noether địa phương là mở (@thm:flm-open).
- Trơn có nghĩa là phẳng với các thớ trơn (@thm:flm-smooth).
- Trên một đường cong, một họ phẳng trên $C \setminus \{o\}$ có đúng một mở rộng phẳng, đó là bao đóng của nó. Thớ trên $o$ là giới hạn phẳng (@thm:flm-limit). Nó có thể có các điểm nhúng, như với các đường bậc ba xoắn (@ex:flm-cubic).
- Đa thức Hilbert là hằng trong một họ xạ ảnh phẳng trên một đáy liên thông (@thm:flm-hilbert), và ta đã chứng minh điều này cho các giới hạn (@prop:flm-limit-hilbert).
- Nếu $A \to B$ là phẳng trung thành thì phức Amitsur là khớp, và một môđun trên $A$ là một môđun trên $B$ với một dữ liệu hạ xuống (@thm:flm-descent).
- Với một mở rộng Galois hữu hạn, một dữ liệu hạ xuống là một tác động nửa tuyến tính, và các vectơ cố định cho không gian trên $K$ (@thm:flm-galois). Đường thẳng xạ ảnh trên $\mathbb{R}$ có một dạng khác nữa, đó là một đường conic không có điểm thực (@ex:flm-conic).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $Z^\ast$ | phần của một họ trên $C \setminus \{o\}$ | @sec:flm-limits |
| $Z_o$ | giới hạn phẳng tại $o$ | @sec:flm-limits |
| $(I : \pi^\infty)$ | bão hòa của $I$ theo tham số $\pi$ | @sec:flm-limits |
| $P_Z$ | đa thức Hilbert của $Z \subseteq \mathbb{P}^n_K$ | @sec:flm-hilbert |
| $B^{\otimes n}$ | tích tensor $B \otimes_A \dots \otimes_A B$ với $n$ nhân tử | @sec:flm-descent |
| $e_i$ | ánh xạ chèn thêm một số $1$ vào sau $i$ nhân tử $B$ | @sec:flm-descent |
| $\varphi_{12}$, $\varphi_{23}$, $\varphi_{13}$ | ba kéo lùi của $\varphi$ lên $B^{\otimes 3}$ | @sec:flm-descent |
| $V^G$ | các vectơ được cố định bởi $G$ | @sec:flm-galois |
| $\rho_s$ | tác động của $s \in G$ lên $Y_L$ | @sec:flm-galois |
