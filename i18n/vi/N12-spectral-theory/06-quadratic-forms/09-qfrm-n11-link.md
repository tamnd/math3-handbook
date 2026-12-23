---
title: "Không gian Sobolev trên các miền"
source: content/N12-spectral-theory/06-quadratic-forms/09-qfrm-n11-link.md
source_hash: "7e883ab4"
translator: agent
reviewed_by: ""
---

## Cùng các không gian đó trong N11 {#sec:qfrm-link-n11 link=N11}

N11 định nghĩa $H_0^1(U)$ là bao đóng của $C_c^\infty(U)$ trong $H^1(U)$ (@def:esb-sobolev-space). Phép thác triển bởi $0$ không làm đổi chuẩn của một hàm thử, nên $Q_U = H_0^1(U)$, và theo @prop:esb-energy-space nó là không gian năng lượng của N9. Trên một miền Lipschitz, @thm:esb-trace-kernel mô tả nó là tập các $u \in H^1(U)$ có vết $0$. Với $p = 2$, các phần 2 và 3 của @prop:esb-zero-rules chứa các khẳng định về sự thuộc vào không gian trong các phần 1 và 3 của @lem:qfrm-lattice. Áp dụng cho $U \cap B$ với một hình cầu lớn $B$, @prop:esb-zero-boundary chứa khẳng định thứ hai của phần 2. Chương này chứng minh lại các kết quả đó vì N11 nằm ngoài bao đóng của N12.

Với $U$ bị chặn, N11 giải $-\Delta u = f$ trong $H_0^1(U)$ bằng định lý Lax-Milgram (phần 2 của @thm:ewk-existence). Nghiệm yếu này là $u = (-\Delta_U)^{-1} f$. Nếu $U$ bị chặn với biên thuộc lớp $C^2$, thì @thm:edq-boundary cho $u \in H^2(U)$, nên
$$ D(-\Delta_U) = H^2(U) \cap H_0^1(U) , $$
với chuẩn đồ thị tương đương với chuẩn của $H^2(U)$ theo @eq:edq-global. Điều này cũng đúng với $U$ lồi (@thm:edq-convex). Tại một góc lõm thì nó sai: @prop:edq-corner xét hàm của @sec:qfrm-opening, và @ex:edq-l-shape là hình chữ L của ta.

N11 chứng minh @lem:qfrm-compact-embedding dưới tên định lý Rellich-Kondrachov (@thm:esm-rellich-kondrachov), và trên các miền Lipschitz thì chứng minh cả cho $H^1(U)$. Quyển đó xét các bài toán Neumann và Robin bằng các dạng của @sec:qfrm-extensions (@thm:ewk-neumann, @prop:ewk-robin) và chặn sai số của phần tử hữu hạn (@thm:ewk-fem).

Chương 8 của N11 tiếp tục @thm:qfrm-dirichlet-compact. @thm:eei-spectrum cho công thức min-max. Phần 3 của @cor:eei-monotone, phát biểu cho mọi $\lambda_k$ trên các tập bị chặn, chứa bất đẳng thức của @prop:qfrm-domain-inclusion cho các tập bị chặn. Trên một miền bị chặn, liên thông, có biên trơn, theo @thm:eei-principal, trị riêng đầu tiên là đơn và có một hàm riêng dương. Theo bất đẳng thức Faber-Krahn (@eq:eei-faber-krahn), hình chữ L, với diện tích $3$, có $\lambda_1 \ge 18.168 / 3 = 6.056$.

::: check chk:qfrm-link-n11
1. Chứng minh rằng phép thác triển bởi $0$ đưa $H_0^1(U)$ của N11 đẳng cự lên toàn bộ $Q_U$.
2. Hình vuông $(0, 1)^2$ là lồi. Theo @thm:edq-convex, những hàm $u \in H_0^1$ nào của hình vuông nằm trong miền xác định của $-\Delta_U$?
:::
