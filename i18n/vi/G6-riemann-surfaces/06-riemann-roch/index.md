---
title: "Định lý Riemann-Roch"
source: content/G6-riemann-surfaces/06-riemann-roch/index.md
source_hash: "45521ff3"
translator: agent
reviewed_by: ""
---

Các hàm phân hình có cực điểm không tệ hơn mức mà một ước $D$ cho phép lập thành một không gian vectơ $L(D)$ có số chiều hữu hạn $l(D)$. Với $\mathbb{P}^1$, một xuyến và $y^2 = x^5 - 1$, ta đã tìm được $l(D)$ trong Chương 5. @fig:rroc-opening cho thấy kết quả: các điểm rời khỏi đường thẳng $\deg D + 1 - g$ khi bậc nhỏ và nằm trên nó khi bậc lớn. Định lý Riemann-Roch nói rằng khoảng cách tới đường thẳng là số chiều của một không gian khác cùng loại, $l(K - D)$, trong đó $K$ là một ước chính tắc. Chỉ với công thức này, ta tìm được mọi mặt giống $0$, phương trình của mọi mặt giống $1$, và những điểm đặc biệt trên mọi mặt có giống ít nhất $2$.

::: figure fig:rroc-opening {fig=g6-rroc-opening width=1}
Số chiều $l(n p)$ như một hàm của bậc $n$ (các chấm) và đường thẳng $n + 1 - g$ (nét đứt). (a) Mặt cầu $\mathbb{P}^1$, $g = 0$. (b) Một xuyến, $g = 1$. (c) Mặt $y^2 = x^5 - 1$ với $p = \infty$, $g = 2$. Các vạch đứng chỉ khoảng cách tới đường thẳng, và khoảng cách đó bằng $l(K - n p)$.
:::

Mục 6.1 nêu bài toán qua các bảng. Mục 6.2 chứng minh bất đẳng thức Riemann bằng cách đếm các vi phân. Mục 6.3 đo vật cản đối với việc tìm một hàm có các đuôi Laurent cho trước bằng một không gian $H^1(D)$, và chứng minh một dạng đầu tiên của định lý. Mục 6.4 dùng thặng dư để đồng nhất không gian này với một không gian các vi phân, và từ đó suy ra định lý. Mục 6.5 rút ra các hệ quả cho giống $0$ và $1$, cho các đường cong phẳng và cho các ước đặc biệt. Mục 6.6 nghiên cứu những cấp cực điểm có thể xảy ra tại một điểm. Mục 6.7 là một liên kết tới các đường cong eliptic.

## Mục tiêu

Sau chương này bạn có thể:

- tính $l(D)$ từ $\deg D$ và $l(K - D)$, và quyết định khi nào số hạng thứ hai bằng $0$;
- dùng thặng dư để quyết định một hàm phân hình với các phần chính cho trước có tồn tại hay không;
- giải thích từng bước của chứng minh: đối đồng điều thứ nhất $H^1(D)$, bước đi từ $D$ đến $D + p$, đẳng thức $h^1(0) = g$, và đối ngẫu Serre;
- chứng minh rằng một mặt giống $0$ là $\mathbb{P}^1$, và tìm phương trình bậc ba của một mặt giống $1$;
- tìm các vi phân chỉnh hình của một đường cong phẳng trơn, và dùng chặn Clifford cho các ước đặc biệt;
- tìm các khoảng trống và trọng số tại một điểm, bằng tay và bằng gói Go `riemannroch`, và định vị các điểm Weierstrass của các mặt siêu eliptic và của hai đường bậc bốn.

## Kiến thức cần có

Từ Chương 1, bạn cần @thm:rsurf-compact-constant, @prop:rsurf-onto và các đường cong phẳng xạ ảnh trơn (@def:rsurf-projective-curve). Từ Chương 2, bạn cần bậc của một ánh xạ cùng @cor:brc-simple-pole, công thức Riemann-Hurwitz (@thm:brc-riemann-hurwitz), giống của một đường cong phẳng (@prop:brc-plane-curve-genus), các mặt siêu eliptic (@def:brc-hyperelliptic) và đường bậc bốn Klein (@prop:brc-klein-automorphisms). Từ Chương 3, bạn cần các toán tử $\partial$ và $\bar\partial$, định lý Stokes (@eq:sdf-stokes), thặng dư cùng định lý thặng dư (@def:sdf-residue, @thm:sdf-residue-theorem). Bạn cũng cần bậc của một vi phân (@thm:sdf-degree) và các vi phân trên đường cong phẳng (@thm:sdf-plane-curve-differentials). Từ Chương 4, bạn cần $\dim \Omega(X) = g$ (@thm:hodg-dimension), tiêu chuẩn cho $\eta = \bar\partial f$ (@cor:hodg-dbar), các vi phân có cực điểm cho trước (@thm:hodg-singularities) và chứng minh của @thm:hodg-functions-exist. Từ Chương 5, bạn cần ước và tương đương tuyến tính (@def:divl-divisor, @def:divl-linear-equivalence), ước chính tắc (@def:divl-canonical), các không gian $L(D)$ cùng @thm:divl-dimension-bound, điểm cơ sở, và ánh xạ của một hệ tuyến tính (@thm:divl-linear-system-map). Từ N5, bạn cần hàm $\wp$, như trong Chương 5.
