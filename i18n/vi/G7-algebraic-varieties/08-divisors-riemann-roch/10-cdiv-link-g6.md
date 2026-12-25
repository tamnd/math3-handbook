---
title: "Liên kết: các mặt Riemann compact"
source: content/G7-algebraic-varieties/08-divisors-riemann-roch/10-cdiv-link-g6.md
source_hash: "01dd399f"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc của G6. Các chương sau không phụ thuộc vào nó.

## Đường cong trên các số phức {#sec:cdiv-g6-link link=G6}

Cho $k = \mathbb{C}$. Tập G6 Mặt Riemann có cùng định lý này với cùng các chữ cái (G6, @thm:rroc-riemann-roch). Ở đó $X$ là một mặt Riemann compact, các hàm là hàm phân hình, và $g$ là số quai. Ở đây $C$ là một tập không điểm của các đa thức, các hàm là hàm hữu tỉ, và $g$ là một độ hụt trong định lý Riemann. Trước hết ta thấy rằng các đối tượng là như nhau.

Cho $C \subseteq \mathbb{P}^n$ là một đường cong xạ ảnh trơn trên $\mathbb{C}$. Gần mỗi điểm, một phần tử đơn trị hóa là một tọa độ phức, theo định lý hàm ẩn. Vậy $C$ là một mặt Riemann compact, nếu nó liên thông. Với tính liên thông ta dùng trường hàm. Theo G6, @thm:acrv-equivalence có một mặt Riemann compact $X$ mà trường $\mathcal{M}(X)$ của nó đẳng cấu với $\mathbb{C}(C)$ trên $\mathbb{C}$. Theo G6, @thm:acrv-algebraic ta có thể lấy $X$ là một đường cong đại số trơn trong một $\mathbb{P}^m$ nào đó. Nó liên thông, và theo G6, @cor:acrv-rational-functions các hàm phân hình của nó là các hàm hữu tỉ. Nó bất khả quy, vì các hàm này lập thành một trường. Vậy $X$ là một đường cong xạ ảnh trơn theo nghĩa của ta với trường hàm của $C$, và $C \cong X$ theo @cor:cdiv-fields. Một đẳng cấu cũng là một đồng phôi trong tôpô thông thường. Vậy $C$ liên thông.

::: proposition prop:cdiv-link (Cùng các ước và cùng giống) {lean="none: Mathlib has no compact Riemann surface of a complex smooth projective curve and no comparison of the two theories"}
Cho $C$ là một đường cong xạ ảnh trơn trên $\mathbb{C}$, được xem như một mặt Riemann compact. Các hàm phân hình của nó là các hàm hữu tỉ của nó. Các cấp, các ước, các không gian $L(D)$ và lớp chính tắc là như nhau trong cả hai lý thuyết, và giống là số quai.
:::

::: proof
Câu đầu tiên là G6, @cor:acrv-rational-functions. Một phần tử đơn trị hóa là một tọa độ địa phương, nên hai cấp của một hàm bằng nhau. Do đó các ước và $L(D)$ trùng nhau. Với $n$ đủ lớn, cả hai lý thuyết đều cho $l(np) = n + 1 - g$, mỗi lý thuyết với số $g$ của mình. Vậy hai số này bằng nhau. Một vi phân hữu tỉ $f \, dx$ là một vi phân phân hình với cùng các cấp, và theo @prop:cdiv-canonical các lớp chính tắc trùng nhau.
:::

Theo cách này, mọi mặt Riemann compact là một đường cong xạ ảnh trơn trên $\mathbb{C}$, và ngược lại. Đường cong $y^2 = x^5 - 1$ là một mặt có hai quai. Số $2$ các cấp cực điểm bị thiếu tại $O$ chính là số quai.

## Hai chứng minh của một định lý

Cả hai chứng minh có cùng một bộ khung. Ta so sánh chúng từng bước một.

| Bước | Chương này | G6 |
| --- | --- | --- |
| Không gian các vật cản | $\mathcal{R}/(\mathcal{R}(D) + k(C))$ | $H^1(D)$ (G6, @def:rroc-h1) |
| Vì sao nó hữu hạn | trường: $k(C)$ hữu hạn trên $k(x)$ | giải tích: các dạng điều hòa |
| Số chiều của nó khi $D = 0$ | $g$, theo định nghĩa của $g$ | $g$, số các vi phân chỉnh hình độc lập |
| Không gian đối ngẫu của nó | $L(K - D)$, bằng tốc độ tăng | $\Omega(D)$, bằng phép ghép cặp thặng dư |
| Tổng các thặng dư | vết xuống đường thẳng | định lý Stokes |

*Không gian.* Trong G6 thành phần $r_p$ là một mầm tại $p$ của một hàm phân hình. Ở đó $H^1(D)$ là thương của không gian các họ này cho các họ với $\operatorname{ord}_p r_p \ge -n_p(D)$ với mọi $p$ và cho các hàm phân hình. Không gian các họ này lớn hơn $\mathcal{R}$ của ta, nhưng không gian thương là như nhau. Thật vậy, cho $t \in k(C)$ là một phần tử đơn trị hóa tại $p$. Một mầm tại $p$ là tổng của hữu hạn số hạng $ct^j$ với $j < -n_p(D)$ và một mầm có cấp ít nhất $-n_p(D)$. Chỉ có hữu hạn $r_p$ cần đến các số hạng như thế. Vậy mỗi họ mầm sai khác một phân bố bởi một họ thuộc loại thứ hai. Nếu hai phân bố có cùng một lớp trong G6 thì chúng có cùng một lớp ở đây, vì mọi hàm phân hình đều nằm trong $k(C)$ (@prop:cdiv-link). Vậy hai không gian thương trùng nhau. Công thức số chiều @eq:cdiv-index là dạng thứ nhất của định lý ở đó (G6, @thm:rroc-first-form).

*Tính hữu hạn.* Trong G6 tính hữu hạn đến từ phân tích Hodge: một hàm với các phần chính cho trước được tìm như nghiệm của một phương trình Laplace (G6, @prop:rroc-h1-zero). Ở đây nó đến từ một cơ sở của $k(C)$ trên $k(x)$. Chứng minh đại số đúng trên mọi trường đóng đại số. Chứng minh giải tích cho nhiều hơn trên $\mathbb{C}$. Nó áp dụng được cho một mặt chưa biết có nằm trong một không gian xạ ảnh hay không, và nó dựng ra các hàm đưa mặt đó vào một không gian như thế.

*Thặng dư.* Trong G6 thặng dư là một tích phân trên một đường tròn nhỏ, và tổng các thặng dư bằng $0$ theo định lý Stokes (G6, @thm:sdf-residue-theorem). Ở đây nó là một hệ số, và tổng bằng $0$ nhờ một phép tính với các vết. Trong cả hai chứng minh, tính đối ngẫu cần một lập luận về số chiều: hai dạng tuyến tính trên không gian các vật cản sai khác một nhân tử hàm (G6, @lem:rroc-functionals, và @prop:cdiv-dual). Vậy hai chứng minh gặp nhau ở phép ghép cặp $(r, \omega) \mapsto \sum_p\operatorname{Res}_p(r_p\omega)$, chính là phép ghép cặp thặng dư của G6, @def:rroc-residue-pairing.

*Mất gì và được gì.* Trên một trường đặc số $p$ không có quai, không có đường tròn và không có dạng điều hòa. Các ước, giống và định lý Riemann-Roch thì vẫn còn. Nhưng trên $\mathbb{C}$ tôpô cho thấy những sự kiện mà chương này không thể thấy, chẳng hạn nhóm $\operatorname{Cl}^0(C)$ là một xuyến phức có số chiều $g$. G6 chứng minh điều này (G6, @thm:ajac-abel và @thm:ajac-inversion).

Theo ngôn ngữ của bó, cả hai không gian các vật cản đều là nhóm đối đồng điều thứ nhất của bó $\mathcal{O}(D)$ của một ước. Không gian thương của ta tính nhóm này với tôpô của tập sách này, còn không gian thương trong G6 tính nó với tôpô thông thường của $\mathbb{C}$. Trên một đường cong hai kết quả bằng nhau, như @prop:cdiv-link cho thấy bằng cách so sánh các số chiều.

::: check chk:cdiv-link-g6
1. Mặt của đường bậc bốn Fermat có bao nhiêu quai, và có bao nhiêu vi phân chỉnh hình độc lập?
2. Trong bước nào của chứng minh ở chương này ta dùng việc $k$ đóng đại số? Trong bước nào của G6 ta dùng việc trường là $\mathbb{C}$?
:::
