---
title: "Tóm tắt"
source: content/C17-convex-analysis/09-conic-duality/summary.md
source_hash: "df845185"
translator: agent
reviewed_by: ""
---

- Cho $K$ là một nón lồi đóng và (P), (D) là cặp của @eq:cprg-pair. Nếu (P) có một điểm chấp nhận được trong $\operatorname{ri} K$, thì $p = d$, (D) có nghiệm khi $p$ hữu hạn, và (D) không có điểm chấp nhận được khi $p = -\infty$. Điều tương tự đúng khi đổi vai trò, với một $y$ có $c - A^* y \in \operatorname{ri} K^*$ (@thm:cdfr-conic-duality). Với $x$ và $y$ chấp nhận được, khe là $\langle c - A^* y, x \rangle \ge 0$, và nó bằng $0$ đúng với các cặp tối ưu có $p = d$. Với $X, S \succeq 0$, $\langle S, X \rangle = 0$ khi và chỉ khi $S X = 0$ (@prop:cdfr-slackness). Khi không có điểm ngặt, có thể có khe với cả hai giá trị đều đạt được (@sec:cdfr-opening), và một giá trị có thể hữu hạn mà không đạt được (@ex:cdfr-not-attained).
- Nhiều nhất một trong hai hệ $A x = b$, $x \in K$ và $A^* y \in K^*$, $\langle b, y \rangle < 0$ có nghiệm. Hệ thứ hai không có nghiệm khi và chỉ khi $b \in \operatorname{cl} A(K)$, và nếu $A(K)$ đóng thì đúng một hệ có nghiệm (@thm:cdfr-alternative). Một hệ vô nghiệm là vô nghiệm yếu nếu $\operatorname{dist}(V, K) = 0$ và vô nghiệm mạnh nếu ngược lại (@def:cdfr-weak-infeasibility). Tính vô nghiệm mạnh có một chứng chỉ $y$ (@cor:cdfr-certificate). Trong $16$ cặp loại F, U, W, S, đúng $11$ cặp xảy ra (@prop:cdfr-kinds).
- Nếu $\ker A \cap K$ là một không gian con, thì $A(K)$ đóng (@prop:cdfr-closed-image). Nếu (P) chấp nhận được hoặc vô nghiệm yếu, thì $p = d$, với một nghiệm của (P) khi $p$ hữu hạn, khi và chỉ khi mỗi điểm $(b, t)$ của $\operatorname{cl} M$ nằm trong nón giá trị $M$ (@lem:cdfr-value-closure, @thm:cdfr-closed-gap). Với một nón đa diện và (P) chấp nhận được, điều này luôn đúng (@cor:cdfr-polyhedral).
- Mặt tối thiểu $\operatorname{face}(S, K)$ của một tập lồi khác rỗng $S \subseteq K$ là mặt duy nhất của $K$ chứa $S$ và có phần trong tương đối giao với $S$ (@def:cdfr-minimal-face, @prop:cdfr-minimal-face). Các mặt của $\mathbb{S}^n_+$ là các tập $\mathcal{F}_L$ với $L$ là các không gian con của $\mathbb{R}^n$, và tất cả đều là mặt lộ (@thm:cdfr-faces-psd). Nón mũ có một tia $R_2$ là một mặt không lộ (@prop:cdfr-faces-exponential). $\mathbb{S}^n_+$ là nón đẹp, và các nón đẹp là nón có mọi mặt lộ (@def:cdfr-nice, @prop:cdfr-psd-nice, @prop:cdfr-nice-exposed).
- Nếu một hệ chấp nhận được $A x = b$, $x \in K$ không có nghiệm trong $\operatorname{ri} K$, thì có một $z = A^* y \in K^* \setminus K^\perp$ với $\langle b, y \rangle = 0$, và mọi nghiệm nằm trong mặt nhỏ hơn $K \cap z^\perp$ (@thm:cdfr-facial-reduction). Lặp lại bước này sẽ đến mặt tối thiểu $F_{\min}$ của tập chấp nhận được, sau nhiều nhất $n$ bước với $\mathbb{S}^n_+$. Số bước nhỏ nhất là bậc kỳ dị (@def:cdfr-singularity-degree). Với (P) chấp nhận được, quy hoạch đối ngẫu trên $F_{\min}^*$ có giá trị $p$, đạt được khi $p$ hữu hạn (@cor:cdfr-reduced-dual).
- Với các quy hoạch nửa xác định, đối ngẫu Ramana luôn có $d_R \le p$, và có $d_R = p$ với một nghiệm của (D$_R$) mỗi khi $p$ hữu hạn. Nó là một quy hoạch nửa xác định có kích thước đa thức (@thm:cdfr-ramana). Vậy tính vô nghiệm của một hệ nửa xác định có một chứng chỉ chính xác bằng một hệ nửa xác định khác (@cor:cdfr-infeasibility-certificate).
- Một hệ nửa xác định cỡ $O(n)$ với dữ liệu nguyên nhỏ có thể buộc $x_n \ge 2^{2^{n-1}}$ (@ex:cdfr-doubly-exponential). Chỉ phát biểu: với một hệ chấp nhận được có bậc kỳ dị $d$, trên mỗi tập compact, khoảng cách đến tập nghiệm nhiều nhất bằng một hằng số nhân với lũy thừa bậc $2^{-d}$ của phần dư (@thm:cdfr-sturm). Số mũ này là tốt nhất khi $d = 2$ (@ex:cdfr-sturm-exponent).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $E_{ij}$ | ma trận có $1$ tại $(i, j)$ và $0$ ở chỗ khác | @sec:cdfr-opening |
| $\operatorname{dist}(V, K)$ | infimum của $\lVert v - k \rVert$ với $v \in V$, $k \in K$ | @sec:cdfr-infeasible |
| $M$ | nón giá trị của (P) | @sec:cdfr-closed |
| $\operatorname{face}(S, K)$ | mặt tối thiểu của $K$ chứa $S$ | @sec:cdfr-faces |
| $\mathcal{F}_L$ | mặt $\{ X \succeq 0 : \operatorname{range} X \subseteq L \}$ của $\mathbb{S}^n_+$ | @sec:cdfr-faces |
| $F_{\min}$ | mặt tối thiểu của tập chấp nhận được của một hệ | @sec:cdfr-reduction |
| $d_F$ | giá trị của quy hoạch đối ngẫu rút gọn | @sec:cdfr-reduction |
| $d_R$ | giá trị của quy hoạch đối ngẫu (D$_R$) của Ramana | @sec:cdfr-ramana |
