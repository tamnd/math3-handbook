---
title: "Bài tập"
source: content/G13-schemes/03-schemes-and-gluing/exercises.md
source_hash: "064b65bf"
translator: agent
reviewed_by: ""
---

::: exercise exr:schm-closed-points-p1 {level=1}
Tìm mọi điểm đóng $x$ của $\mathbb{P}^1$ trên $\mathbb{F}_2$ với $[\kappa(x) : \mathbb{F}_2] \le 3$. Có bao nhiêu cấu xạ $\operatorname{Spec}\mathbb{F}_8 \to \mathbb{P}^1_{\mathbb{F}_2}$, và chúng đi đến những điểm nào?
:::

::: exercise exr:schm-z9 {level=1}
Liệt kê các điểm của $\mathbb{P}^1_{\mathbb{Z}}(\mathbb{Z}/9)$. Bao nhiêu điểm trong số đó thu gọn thành mỗi điểm trên $\mathbb{F}_3$?
:::

::: exercise exr:schm-disjoint {level=1}
Cho $X$ và $Y$ là các lược đồ.

1. Tìm các hàm toàn cục trên hợp rời $X \sqcup Y$.
2. Chứng tỏ rằng $X \sqcup Y$ là afin khi và chỉ khi $X$ và $Y$ là afin.
:::

::: exercise exr:schm-axes {level=1}
Tìm các điểm tổng quát của các thành phần bất khả quy của $\operatorname{Spec} k[x, y]/(xy)$ với một trường $k$, và các vành địa phương tại các điểm này. Làm tương tự với $\operatorname{Spec}\mathbb{Z}[x]/(6x)$.
:::

::: exercise exr:schm-sections-meet {level=2}
1. Các lát cắt $1$ và $7$ của $\mathbb{P}^1_{\mathbb{Z}}$ gặp nhau ở đâu?
2. Chứng tỏ rằng không có lát cắt nào của $\mathbb{P}^1_{\mathbb{Z}}$ tránh được cả ba lát cắt $0$, $1$ và $\infty$.
3. Tìm mọi số $t \in \mathbb{Q}$ có lát cắt không gặp lát cắt nào trong số $0$, $1$ và $\infty$ trên bất kỳ số nguyên tố $p \ne 2$ nào.
:::

::: exercise exr:schm-open-noetherian {level=2}
Chứng tỏ rằng mọi lược đồ con mở của một lược đồ Noether là Noether. Cho ví dụ về một lược đồ tựa compact có một lược đồ con mở không tựa compact.
:::

::: exercise exr:schm-quasi-compact {level=2}
Chứng tỏ rằng một lược đồ là tựa compact khi và chỉ khi nó là một hợp hữu hạn của các tập mở afin. Từ đó suy ra rằng $X_f$ là tựa compact khi $X$ là một lược đồ tựa compact và $f \in \Gamma(X, \mathcal{O}_X)$.
:::

::: exercise exr:schm-local-maps {level=2}
1. Cho $R$ là một vành địa phương và $X$ là một lược đồ. Chứng tỏ rằng các cấu xạ $\operatorname{Spec} R \to X$ tương ứng một-một với các cặp $(x, \varphi)$ gồm một điểm $x \in X$ và một đồng cấu địa phương $\varphi : \mathcal{O}_{X,x} \to R$.
2. Cho $X$ là đường thẳng có hai gốc trên một trường $k$. Tìm một cấu xạ $\operatorname{Spec}(k \times k) \to X$ có ảnh không nằm trong tập mở afin nào.
:::

::: exercise exr:schm-noetherian-qs {level=2}
Chứng tỏ rằng mọi lược đồ Noether địa phương là tựa tách. Giao của hai tập mở afin của một lược đồ Noether có luôn là afin không?
:::

::: exercise exr:schm-two-origins-plane {level=3}
Cho $S$ là một vành đa thức trên một trường theo $n \ge 2$ biến, hoặc theo vô hạn biến $x_1, x_2, \dots$, và cho $o$ là điểm của iđêan sinh bởi mọi biến. Cho $X$ được dán từ hai bản sao của $\operatorname{Spec} S$ dọc theo $\operatorname{Spec} S \setminus \{o\}$ bằng cấu xạ đồng nhất.

1. Chứng tỏ rằng $X$ là tựa tách khi có hữu hạn biến.
2. Chứng tỏ rằng $X$ không phải là tựa tách khi có vô hạn biến.
3. Chứng tỏ rằng trong cả hai trường hợp @eq:schm-qcqs là một đẳng cấu với $X$ này và mọi $f$. Vậy điều kiện trong @lem:schm-qcqs là đủ nhưng không cần.
:::

::: exercise exr:schm-stalks {level=3}
1. Chứng tỏ rằng một lược đồ là rút gọn khi và chỉ khi mọi thớ của bó cấu trúc của nó là rút gọn.
2. Cho ví dụ về một lược đồ không phải là lược đồ nguyên mà các thớ của bó cấu trúc đều là trường.
3. Cho $X$ là một lược đồ Noether liên thông khác rỗng, trong đó mọi thớ của bó cấu trúc là miền nguyên. Chứng tỏ rằng $X$ là lược đồ nguyên.
:::

::: exercise exr:schm-no-qc {level=3}
Cho $k$ là một trường.

1. Cho $X = \bigsqcup_{n \ge 1} \operatorname{Spec} k[t]/(t^n)$ và $f = (t, t, \dots)$. Chứng tỏ rằng phần 1 của @lem:schm-qcqs sai với $X$ và $f$.
2. Cho $X = \bigsqcup_{n \ge 1} \operatorname{Spec} k[t]$ và $f = (t, t, \dots)$. Chứng tỏ rằng phần 2 của bổ đề sai, và rằng phần 1 đúng.
:::

::: exercise exr:schm-class-group {level=3}
Cho $B = \mathbb{Z}[\sqrt{-5}]$, $w = 1 + \sqrt{-5}$ và $\bar{w} = 1 - \sqrt{-5}$, nên $w\bar{w} = 6$.

1. Chứng tỏ rằng vectơ $(2, w)$ trên $D(2)$ và vectơ $(\bar{w}, 3)$ trên $D(3)$ cho một cấu xạ $h : \operatorname{Spec} B \to \mathbb{P}^1_{\mathbb{Z}}$.
2. Chứng tỏ rằng $h$ không có dạng $[a]$ với một vectơ unimodular $a \in B^2$ nào. Dùng việc iđêan $(2, w)$ không phải là iđêan chính (@prop:dede-class-z-sqrt-5).
:::

::: exercise exr:schm-finite-not-affine {level=3}
Cho $R_1$ và $R_2$ là các vành định giá rời rạc có cùng trường các thương $K$. Dán $\operatorname{Spec} R_1$ và $\operatorname{Spec} R_2$ dọc theo điểm mở $\operatorname{Spec} K$ bằng ánh xạ đồng nhất của $K$. Kết quả $X$ có ba điểm. Chứng tỏ rằng $X$ là afin khi và chỉ khi $R_1 \ne R_2$. Gợi ý: với $R_1 \ne R_2$, tìm một hàm có giá trị $0$ tại một điểm đóng và $1$ tại điểm đóng kia.
:::

::: exercise exr:schm-origins-automorphisms {level=3}
Cho $X$ là đường thẳng có hai gốc trên một trường $k$. Xét nhóm gồm các tự đẳng cấu của $X$ có phép kéo lùi các hàm là $k$-tuyến tính. Chứng tỏ rằng nhóm này là $k^\times \times \mathbb{Z}/2$.
:::

::: exercise exr:schm-no-closed-point {level=4 source=schwede2005}
1. Chứng tỏ rằng mọi lược đồ tựa compact khác rỗng có một điểm đóng.
2. Cho $k$ là một trường, $K = k(x_1, x_2, \dots)$, và cho $G$ là nhóm các dãy số nguyên chỉ có hữu hạn số hạng khác không. Sắp thứ tự từ điển trên $G$: ta có $\alpha > 0$ nếu số hạng khác không đầu tiên của $\alpha$ là dương. Dựng một định giá $v : K^\times \to G$ sao cho $v(x_i)$ là vectơ đơn vị thứ $i$.
3. Cho $V$ là vành định giá của $v$ và $\mathfrak{m}$ là iđêan tối đại của nó. Chứng tỏ rằng lược đồ $\operatorname{Spec} V \setminus \{\mathfrak{m}\}$ khác rỗng và không có điểm đóng nào.
:::

::: exercise exr:schm-count {level=2 compute=true}
1. Dùng @alg:schm-points để đếm các điểm của $\mathbb{P}^1$ và $\mathbb{P}^2$ trên $\mathbb{Z}/m$ với mọi $m \le 100$, và so sánh với @prop:schm-counts.
2. Với những $m \le 100$ nào thì $\mathbb{P}^1$ có nhiều điểm nhất trên $\mathbb{Z}/m$?
3. Tìm mọi $m$ sao cho $\mathbb{P}^1$ có đúng $12$ điểm trên $\mathbb{Z}/m$. Vì sao chỉ cần tìm đến $m = 11$ là đủ?
:::

::: exercise exr:schm-lean {level=2 lean=true}
Cho $U$ là một tập mở afin của một lược đồ $X$ với $U = X$ như các tập hợp. Chứng tỏ trong Lean rằng $X$ là một lược đồ afin.
:::

::: lean exr:schm-lean
:::

## Cùng trao đổi

1. Một đa tạp trong hình học vi phân được dán từ các tập mở của $\mathbb{R}^n$, và mọi bản đồ của nó trông giống nhau. Đối với một lược đồ, cái gì thay chỗ số chiều của một bản đồ? Những khẳng định nào về các bản đồ không còn đúng nữa?
2. Các điểm của một lược đồ, các điểm với giá trị trong một trường và các điểm với giá trị trong mọi vành là ba câu trả lời cho câu hỏi “một điểm là gì?”. Khi nào bạn cần mỗi loại?
3. Vì sao ta đòi hỏi một vành địa phương trong @thm:schm-local-points? Thảo luận xem các phần tử khả nghịch $v_{ij}$ trên các phần giao đo cái gì.

Dự án: dán hai đường thẳng afin trên $\mathbb{Z}$ dọc theo $D(t^2 - t)$ và $D(u^2 - u)$ theo càng nhiều cách càng tốt. Tìm các hàm toàn cục của mỗi kết quả, và quyết định xem những kết quả nào đẳng cấu với nhau.
