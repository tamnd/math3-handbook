---
title: "Bậc"
source: content/G14-cohomology-of-schemes/06-riemann-roch-curves/02-rrcv-degree.md
source_hash: "034f20c6"
translator: agent
reviewed_by: ""
---

## Đường cong và bậc

Trong chương này, một *đường cong* trên một trường $k$ là một lược đồ xạ ảnh khác rỗng trên $k$ mà mọi thành phần bất khả quy đều có số chiều $1$. Nó có thể khả quy, kỳ dị hoặc không rút gọn, và nó có thể có các điểm nhúng. Mỗi phát biểu đều nói rõ nó cần thêm những tính chất nào. Nếu ta không nói gì khác, một *điểm* $P$ của một đường cong là một điểm đóng, và $\deg P = [\kappa(P) : k]$ là bậc của điểm đó. Số này là hữu hạn (@prop:mph-closed-points).

Trong Mục 6.1, số $n$ là cấp của cực điểm mà ta cho phép. Theo @eq:rrcv-opening-euler, nó cũng là $\chi(\mathcal{O}_C(nP)) - \chi(\mathcal{O}_C)$. Hiệu này có nghĩa với mọi phân thớ đường trên mọi đường cong.

::: definition def:rrcv-degree (Bậc) {lean="none: Mathlib không có đặc trưng Euler của một bó mạch lạc"}
Cho $C$ là một đường cong trên một trường $k$.

1. **Bậc của bó khả nghịch** $\mathcal{L}$ trên $C$ là số nguyên $\deg\mathcal{L} = \chi(\mathcal{L}) - \chi(\mathcal{O}_C)$.
2. **Bậc của phân thớ vectơ** $\mathcal{E}$ trên $C$, tức là của một bó tự do địa phương hạng $r$, là $\deg\mathcal{E} = \chi(\mathcal{E}) - r\chi(\mathcal{O}_C)$.
:::

Trên $\mathbb{P}^1_k$ ta được $\deg\mathcal{O}(m) = (m + 1) - 1 = m$ (@cor:cpsp-numbers). Vậy định nghĩa này phù hợp với định nghĩa cho $\mathbb{P}^1$ trong @def:cpsp-splitting-type. Với một đường cong phẳng $X$ bậc $d$, dãy của phương trình của nó cho ta $\chi(\mathcal{O}_X(m)) = \binom{m+2}{2} - \binom{m+2-d}{2}$, xem như các đa thức theo $m$. Vậy
$$ \deg\mathcal{O}_X(1) = 2 - (2 - d) = d . $$ {#eq:rrcv-plane-degree}
Một mở rộng trường $K/k$ không làm thay đổi bậc, vì nó không làm thay đổi $\chi$ (@prop:sfin-euler). Nhưng bậc phụ thuộc vào $k$: mọi bậc trên một đường cong trên $\mathbb{C}$ đều tăng gấp đôi nếu ta xem nó như một đường cong trên $\mathbb{R}$. Theo định nghĩa,
$$ \chi(\mathcal{E}) = \deg\mathcal{E} + r\chi(\mathcal{O}_C) . $$ {#eq:rrcv-euler}
Đây là một nửa của định lý Riemann-Roch. Nội dung thật sự nằm ở các quy tắc tính bậc mà không dùng đối đồng điều.

Để phát biểu quy tắc thứ nhất, gọi $C_1, \dots, C_s$ là các thành phần bất khả quy của $C$ với các cấu trúc rút gọn, như trong @fig:rrcv-degree, và gọi $\eta_j$ là điểm tổng quát của $C_j$. Vành địa phương $\mathcal{O}_{C, \eta_j}$ có số chiều $0$, nên mọi môđun hữu hạn sinh trên nó đều có độ dài hữu hạn.

::: figure fig:rrcv-degree {fig=g14-rrcv-degree width=0.9}
Một đường cong có hai thành phần gặp nhau tại hai điểm. Một phân thớ đường trên đó có một bậc trên mỗi thành phần, và bậc của nó là tổng của các bậc này. Các chấm là các không điểm của một lát cắt, kèm theo bội của chúng.
:::

::: theorem thm:rrcv-degree (Các quy tắc tính bậc) {lean="none: Mathlib không có đặc trưng Euler của một bó mạch lạc"}
Cho $C$ là một đường cong trên một trường $k$, và cho $\mathcal{E}$ và $\mathcal{E}'$ là các bó tự do địa phương có hạng lần lượt là $r$ và $r'$ trên $C$.

1. Với mỗi bó mạch lạc $\mathcal{G}$ trên $C$ ta có
$$ \chi(\mathcal{G} \otimes \mathcal{E}) = r\chi(\mathcal{G}) + \sum_{j=1}^s \ell(\mathcal{G}_{\eta_j})\deg(\mathcal{E}|_{C_j}) . $$ {#eq:rrcv-twist}

2. Ta có $\deg\mathcal{E} = \sum_{j=1}^s m_j\deg(\mathcal{E}|_{C_j})$ với các bội $m_j = \ell(\mathcal{O}_{C, \eta_j})$.
3. Ta có $\deg(\mathcal{E}' \otimes \mathcal{E}) = r\deg\mathcal{E}' + r'\deg\mathcal{E}$. Nói riêng, $\deg : \operatorname{Pic} C \to \mathbb{Z}$ là một đồng cấu nhóm.
4. Bậc có tính cộng tính: một dãy khớp $0 \to \mathcal{E}_1 \to \mathcal{E}_2 \to \mathcal{E}_3 \to 0$ các bó tự do địa phương cho ta $\deg\mathcal{E}_2 = \deg\mathcal{E}_1 + \deg\mathcal{E}_3$.
5. Giá của một ước Cartier hữu hiệu $D$ trên $C$ là một tập hữu hạn các điểm đóng, và
$$ \deg\mathcal{O}_C(D) = \dim_k\Gamma(D, \mathcal{O}_D) = \sum_{P \in D} \ell(\mathcal{O}_{D, P})\deg P . $$ {#eq:rrcv-degree-divisor}
:::

::: proof

1. Ta dùng phép tháo gỡ. Gọi $\mathcal{C}$ là lớp các bó mạch lạc $\mathcal{G}$ thỏa mãn @eq:rrcv-twist. Phép lấy tích tensor với $\mathcal{E}$ là khớp, và $\chi$ cũng như độ dài đều cộng tính (@prop:sfin-euler, @thm:flen-length-additive). Vậy cả hai vế đều cộng tính theo các dãy khớp ngắn, và $\mathcal{C}$ thỏa mãn điều kiện (a) của @lem:sfin-devissage. Để kiểm tra điều kiện (b), cho $Z$ là một lược đồ con đóng nguyên của $C$. Khi đó $Z$ là một điểm đóng $P$ hoặc là một trong các $C_j$.

   Với $Z = P$, ta lấy bó chọc trời $\kappa(P)$. Ta có $\kappa(P) \otimes \mathcal{E} \cong \kappa(P)^r$, và mọi thớ tại các $\eta_j$ đều bằng $0$. Vậy cả hai vế đều là $r\deg P$.

   Với $Z = C_j$, ta lấy $\mathcal{G} = \mathcal{O}_{C_j}$. Thớ của bó này tại $\eta_j$ có độ dài $1$, và các thớ tại những điểm tổng quát còn lại bằng $0$. Vế trái là $\chi(C_j, \mathcal{E}|_{C_j})$ theo phần 4 của @prop:sfin-euler. Số này bằng vế phải, theo định nghĩa của bậc trên $C_j$.

   Vậy $\mathcal{C}$ chứa mọi bó mạch lạc.
2. Đây là phần 1 với $\mathcal{G} = \mathcal{O}_C$.
3. Trong phần 1, lấy $\mathcal{G} = \mathcal{E}'$. Thớ $\mathcal{E}'_{\eta_j}$ có độ dài $r'm_j$. Cùng với phần 2, ta được $\chi(\mathcal{E}' \otimes \mathcal{E}) = r\chi(\mathcal{E}') + r'\deg\mathcal{E}$. Hãy trừ $rr'\chi(\mathcal{O}_C)$ ở cả hai vế.
4. Cả $\chi$ lẫn hạng đều cộng tính.
5. Ở gần một điểm của $D$, gọi $f = 0$ là phương trình của $D$. Các iđêan nguyên tố tối tiểu của một vành Noether là các iđêan nguyên tố liên kết, nên $f$ không thuộc iđêan nào trong số đó (@thm:pdec-zero-divisors). Do đó $D$ không chứa $\eta_j$ nào, và $D$ là một tập hữu hạn các điểm đóng. Một bó khả nghịch trên lược đồ hữu hạn $D$ là tầm thường. Vậy dãy khớp của $D$, xoắn với $\mathcal{O}_C(D)$, là
$$ 0 \to \mathcal{O}_C \to \mathcal{O}_C(D) \to \mathcal{O}_D \to 0 , $$ {#eq:rrcv-divisor-sequence}
   và dãy này cho ta $\deg\mathcal{O}_C(D) = \chi(\mathcal{O}_D) = \dim_k\Gamma(D, \mathcal{O}_D)$. Một môđun có độ dài $m$ trên $\mathcal{O}_{D, P}$ có số chiều $m\deg P$ trên $k$.
:::

Cho $C$ là nguyên và chính quy. Khi đó các vành địa phương tại các điểm đóng là các vành định giá rời rạc, một ước là một tổng hữu hạn $D = \sum_P n_PP$, và mọi phân thớ đường đều có dạng $\mathcal{O}_C(D)$ với một ước $D$ nào đó (@thm:lbd-factorial, @thm:lbd-cartier-pic). Các phần 3 và 5 cho ta $\deg\mathcal{O}_C(D) = \sum_P n_P\deg P$. Với $k$ đóng đại số, đây là bậc trong G7. Một hàm hữu tỉ $f$ khác không cho ta $\mathcal{O}_C(\operatorname{div} f) \cong \mathcal{O}_C$, nên $\operatorname{div} f$ có bậc $0$.

::: corollary cor:rrcv-sections (Có lát cắt khác không thì bậc không âm) {lean="none: Mathlib không có đặc trưng Euler của một bó mạch lạc"}
Cho $C$ là một đường cong nguyên trên một trường $k$ và $\mathcal{L}$ là một bó khả nghịch trên $C$ với $H^0(C, \mathcal{L}) \neq 0$. Khi đó $\deg\mathcal{L} \geq 0$. Nếu $\deg\mathcal{L} = 0$ thì $\mathcal{L} \cong \mathcal{O}_C$.
:::

::: proof
Cho $s \neq 0$ là một lát cắt. Trên một lược đồ nguyên, lát cắt này là chính quy, nên $\mathcal{L} \cong \mathcal{O}_C(Z(s))$ theo @prop:lbd-zeros. Bậc là $\dim_k\Gamma(Z(s), \mathcal{O}_{Z(s)}) \geq 0$. Nếu bậc bằng $0$ thì $Z(s)$ là rỗng, và $s$ là một cơ sở của $\mathcal{L}$.
:::

Trên một đường cong khả quy, khẳng định này là sai. Cho $C$ gồm hai đường thẳng trong mặt phẳng, và cho $\mathcal{L}$ có bậc lần lượt là $1$ và $-5$ trên hai đường thẳng đó. Một lát cắt trên đường thẳng thứ nhất triệt tiêu tại điểm chung thì thác triển được bởi $0$. Vậy $\mathcal{L}$ có một lát cắt khác không, và bậc của nó là $-4$.

## Kéo lùi

Cho $f : C \to D$ là một cấu xạ hữu hạn giữa các đường cong trên $k$, trong đó $D$ là nguyên, với điểm tổng quát $\eta$. *Bậc* $\deg f$ của $f$ là số chiều của $(f_\ast\mathcal{O}_C)_\eta$ trên trường hàm $K(D)$. Nếu $C$ là nguyên thì đó là bậc $[K(C) : K(D)]$ của mở rộng trường.

::: proposition prop:rrcv-pullback (Bậc của một kéo lùi) {lean="none: Mathlib không có đặc trưng Euler của một bó mạch lạc"}
Cho $f : C \to D$ là một cấu xạ hữu hạn giữa các đường cong trên một trường $k$, với $D$ là nguyên. Với mỗi bó tự do địa phương $\mathcal{E}$ trên $D$ ta có $\deg f^\ast\mathcal{E} = \deg f \cdot \deg\mathcal{E}$.
:::

::: proof
Đặt $\mathcal{G} = f_\ast\mathcal{O}_C$ và gọi $r$ là hạng của $\mathcal{E}$. Công thức chiếu (@prop:cech-projection) cho ta $f_\ast f^\ast\mathcal{E} \cong \mathcal{G} \otimes \mathcal{E}$. Một cấu xạ hữu hạn giữ nguyên đặc trưng Euler. Vậy @eq:rrcv-twist trên $D$ cho ta
$$ \chi(C, f^\ast\mathcal{E}) = \chi(D, \mathcal{G} \otimes \mathcal{E}) = r\chi(D, \mathcal{G}) + \ell(\mathcal{G}_\eta)\deg\mathcal{E} = r\chi(C, \mathcal{O}_C) + \deg f \cdot \deg\mathcal{E} . $$
:::

Cho $C$ và $D$ là nguyên và chính quy, cho $Q \in D$, và cho $t$ là một phần tử sinh của iđêan tối đại của $\mathcal{O}_{D, Q}$. *Chỉ số phân nhánh* $e_P$ của $f$ tại một điểm $P$ nằm trên $Q$ là cấp của $t$ trong $\mathcal{O}_{C, P}$. Kéo lùi của ước $Q$ là $\sum_{f(P) = Q} e_PP$. Vậy mệnh đề trên, áp dụng cho $\mathcal{O}_D(Q)$, nói rằng
$$ \sum_{f(P) = Q} e_P\,[\kappa(P) : \kappa(Q)] = \deg f . $$ {#eq:rrcv-fibre}
Công thức này mở rộng @thm:cdiv-degree sang mọi trường.

## Dồi dào nghĩa là có bậc dương

::: proposition prop:rrcv-ample (Các phân thớ đường dồi dào trên một đường cong) {lean="none: Mathlib không có đặc trưng Euler của một bó mạch lạc"}
Cho $C$ là một đường cong trên một trường $k$ với các thành phần bất khả quy $C_1, \dots, C_s$ mang các cấu trúc rút gọn. Một bó khả nghịch $\mathcal{L}$ trên $C$ là dồi dào khi và chỉ khi $\deg(\mathcal{L}|_{C_j}) > 0$ với mọi $j$.
:::

::: proof
Theo @cor:sfin-ample-reduced, $\mathcal{L}$ là dồi dào khi và chỉ khi mọi $\mathcal{L}|_{C_j}$ đều dồi dào. Vậy ta có thể giả sử rằng $C$ là nguyên.

Giả sử $\deg\mathcal{L} > 0$, và cho $\mathcal{H}$ là một bó khả nghịch dồi dào trên $C$. Theo @thm:rrcv-degree, số $\chi(\mathcal{L}^m \otimes \mathcal{H}^{-1}) = m\deg\mathcal{L} - \deg\mathcal{H} + \chi(\mathcal{O}_C)$ là dương với một $m \geq 1$ nào đó. Vậy bó này có một lát cắt khác không. Gọi $D$ là ước các không điểm của lát cắt đó. Khi đó $\mathcal{L}^m \cong \mathcal{H}(D)$, và ta dùng @thm:sfin-ample để chỉ ra rằng $\mathcal{H}(D)$ là dồi dào. Cho $\mathcal{F}$ là một bó mạch lạc trên $C$ và $n \geq 0$. Ánh xạ $\mathcal{F} \otimes \mathcal{H}^n \to \mathcal{F} \otimes \mathcal{H}^n(nD)$ là một đẳng cấu ở ngoài $D$. Vậy hạt nhân và đối hạt nhân của nó có giá hữu hạn, và vì $H^2 = 0$ trên một đường cong, ánh xạ
$$ H^1(C, \mathcal{F} \otimes \mathcal{H}^n) \to H^1(C, \mathcal{F} \otimes \mathcal{H}(D)^n) $$ {#eq:rrcv-ample-onto}
là toàn ánh. Với mọi $n$ đủ lớn, nhóm bên trái bằng $0$, và khi đó nhóm bên phải bằng $0$. Vậy $\mathcal{L}^m$ là dồi dào, và $\mathcal{L}$ là dồi dào (@lem:lbd-ample-rules).

Đảo lại, giả sử $\mathcal{L}$ là dồi dào. Có một lũy thừa $\mathcal{L}^m$ với $m \geq 1$ sinh bởi các lát cắt toàn cục. Theo @cor:rrcv-sections, bậc của lũy thừa này ít nhất là $0$, và nếu bậc bằng $0$ thì $\mathcal{L}^m \cong \mathcal{O}_C$. Trong trường hợp này $\mathcal{O}_C$ là dồi dào, nên bó iđêan $\mathcal{I}_P$ của một điểm $P$ sinh bởi các lát cắt toàn cục. Nhưng $H^0(C, \mathcal{O}_C)$ là một trường theo @cor:sfin-functions. Một phần tử triệt tiêu tại $P$ thì bằng $0$, nên $H^0(C, \mathcal{I}_P) = 0$ và $\mathcal{I}_P = 0$. Điều này sai. Vậy $\deg\mathcal{L} > 0$.
:::

::: check chk:rrcv-degree

1. Cho $X$ là đường thẳng kép $x_0^2 = 0$ trong $\mathbb{P}^2_k$ và $L$ là đường thẳng $x_0 = 0$. Tìm $\deg\mathcal{O}_X(1)$ và $\deg\mathcal{O}_L(1)$, và kiểm tra phần 2 của định lý.
2. Cho $C$ là nguyên với $H^0(C, \mathcal{O}_C) = k$, và cho $\mathcal{L}$ có bậc $0$ với $\mathcal{L} \not\cong \mathcal{O}_C$. Tìm $h^0(\mathcal{L})$ và $h^1(\mathcal{L})$.
3. Các phân thớ đường trên đường conic $x^2 + y^2 + z^2 = 0$ trên $\mathbb{R}$ có những bậc nào? Hãy dùng kết quả rằng $\chi(\mathcal{O}) = 1$ và rằng đường conic này không có điểm thực nào.
:::
