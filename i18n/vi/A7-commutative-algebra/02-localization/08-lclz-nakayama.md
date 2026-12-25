---
title: Vành địa phương và bổ đề Nakayama
source: content/A7-commutative-algebra/02-localization/08-lclz-nakayama.md
source_hash: "86f54d23"
translator: agent
reviewed_by: ""
---

Trên một vành địa phương, bổ đề Nakayama biến các câu hỏi về phần tử sinh thành đại số tuyến tính trên trường thặng dư. A6 đã chứng minh bổ đề cho mọi vành (A6, @thm:jrad-nakayama): nếu $M$ hữu hạn sinh và $JM = M$ với căn Jacobson $J$, thì $M = 0$. Trên một vành địa phương, $J$ là iđêan tối đại $\mathfrak{m}$. Phép địa phương hóa biến mọi iđêan nguyên tố thành iđêan tối đại của một vành địa phương, nên giờ đây bổ đề áp dụng được gần mỗi điểm của $\operatorname{Spec} A$.

::: proposition prop:lclz-generators (Phần tử sinh tại một iđêan nguyên tố)
Cho $M$ là một $A$-môđun hữu hạn sinh và $\mathfrak{p}$ là một iđêan nguyên tố. Số phần tử ít nhất sinh ra $M_{\mathfrak{p}}$ trên $A_{\mathfrak{p}}$ là $\dim_{k(\mathfrak{p})} M_{\mathfrak{p}}/\mathfrak{p}M_{\mathfrak{p}}$. Các phần tử của $M_{\mathfrak{p}}$ sinh ra nó đúng khi ảnh của chúng sinh ra không gian vectơ này.
:::

::: proof
Vành $A_{\mathfrak{p}}$ là vành địa phương với iđêan tối đại $\mathfrak{p}A_{\mathfrak{p}}$ và trường thặng dư $k(\mathfrak{p})$, theo @prop:lclz-local. Môđun $M_{\mathfrak{p}}$ được sinh bởi ảnh của các phần tử sinh của $M$. Áp dụng A6, @prop:jrad-minimal-generators, và A6, @cor:jrad-lift-generators, cho $M_{\mathfrak{p}}$ trên $A_{\mathfrak{p}}$.
:::

::: lean prop:lclz-generators
:::

Không gian vectơ này cũng là $M \otimes_A k(\mathfrak{p})$. Thật vậy, $N \otimes_R R/I \cong N/IN$ với một môđun $N$ trên một vành $R$, và $M \otimes_A k(\mathfrak{p}) \cong M_{\mathfrak{p}} \otimes_{A_{\mathfrak{p}}} k(\mathfrak{p})$ theo A6, @thm:injf-localization-tensor. Vậy để đếm chỉ cần một ma trận trình bày rút gọn vào $k(\mathfrak{p})$. Nếu $M$ có $n$ phần tử sinh và các cột của $P$ sinh ra các quan hệ giữa chúng, thì $M \otimes_A k(\mathfrak{p})$ là đối hạt nhân của $\bar P$, có số chiều $n - \operatorname{rank}\bar P$. Các iđêan Fitting của A6 (@def:talg-fitting-ideal) ghi lại các hạng này cho mọi iđêan nguyên tố cùng một lúc.

::: proposition prop:lclz-fitting-generators (Iđêan Fitting đếm số phần tử sinh địa phương)
Cho $M$ là một $A$-môđun hữu hạn sinh, $\mathfrak{p}$ là một iđêan nguyên tố và $j \ge 0$. Khi đó $M_{\mathfrak{p}}$ được sinh bởi $j$ phần tử đúng khi $\operatorname{Fitt}_j(M) \not\subseteq \mathfrak{p}$.
:::

::: lean prop:lclz-fitting-generators
:::

Chứng minh là @exr:lclz-fitting-generators. Nó có hai bước. Phép địa phương hóa bảo toàn một trình bày, nên $\operatorname{Fitt}_j(M_{\mathfrak{p}}) = \operatorname{Fitt}_j(M)A_{\mathfrak{p}}$, và theo @lem:lclz-ideals iđêan này bằng $A_{\mathfrak{p}}$ đúng khi $\operatorname{Fitt}_j(M) \not\subseteq \mathfrak{p}$. Trên một vành địa phương, ta trình bày $M$ trên một hệ phần tử sinh tối tiểu. Khi đó mọi quan hệ đều có hệ số trong $\mathfrak{m}$, nên các iđêan Fitting có chỉ số nhỏ hơn số phần tử sinh ít nhất đều nằm trong $\mathfrak{m}$.

Với $j = 0$, điều này nói rằng $M_{\mathfrak{p}} = 0$ đúng khi $\operatorname{Fitt}_0(M) \not\subseteq \mathfrak{p}$. Vậy $\operatorname{Supp} M = V(\operatorname{Fitt}_0(M))$, cùng một tập đóng với $V(\operatorname{Ann}(M))$ trong @thm:lclz-support. Hai iđêan này có thể khác nhau: A6, @prop:talg-fitting-annihilator, chỉ cho $\operatorname{Fitt}_0(M) \subseteq \operatorname{Ann}(M)$.

::: example ex:lclz-fitting (Phần tử sinh của một môđun trên $\mathbb{Z}$, xét từng số nguyên tố)
Cho $M$ là đối hạt nhân của
$$ P = \begin{bmatrix} 2 & 4 & 0 \\ 2 & 14 & 10 \end{bmatrix} , $$
một môđun với hai phần tử sinh và ba quan hệ. Các định thức con cấp $2 \times 2$ là $20$, $20$ và $40$, nên $\operatorname{Fitt}_0(M) = (20)$. Các phần tử của ma trận cho $\operatorname{Fitt}_1(M) = (2)$. Vì $\operatorname{Fitt}_2(M) = \mathbb{Z}$, môđun $M_{(p)}$ cần $2$ phần tử sinh tại $p = 2$, một tại $p = 5$, và không cần phần tử nào tại mọi số nguyên tố khác. Thật vậy $M \cong \mathbb{Z}/2 \oplus \mathbb{Z}/10$, với $\operatorname{Ann}(M) = (10)$. Theo môđun $2$ ma trận bằng $0$, và theo môđun $5$ nó có hạng $1$. Hàm `Generators` trong `examples/A7/localize/` tính $n - \operatorname{rank}\bar P$, và phép kiểm thử của nó kiểm tra các số này (@fig:lclz-nakayama).
:::

::: figure fig:lclz-nakayama {fig=a7-lclz-nakayama width=0.9}
Số phần tử sinh của $M_{(p)}$ với môđun của @ex:lclz-fitting, mỗi số nguyên tố một cột chấm. Trên $2$ cần hai phần tử, đó là điểm của $V(\operatorname{Fitt}_1)$. Trên $5$ cần một phần tử, đó là điểm còn lại của $V(\operatorname{Fitt}_0)$. Ở những nơi khác không cần phần tử nào.
:::

Các iđêan Fitting cũng cho thấy một iđêan có thể cần nhiều phần tử sinh hơn tại một điểm như thế nào. Cho $A = k[x, y]$ và $M = \mathfrak{m} = (x, y)$. Các phần tử sinh $x$ và $y$ có quan hệ $y \cdot x - x \cdot y = 0$, và các quan hệ là các bội của $(y, -x)$, vì $k[x, y]$ là một miền phân tích duy nhất. Vậy $\operatorname{Fitt}_0(\mathfrak{m}) = 0$ và $\operatorname{Fitt}_1(\mathfrak{m}) = (x, y)$. Theo @prop:lclz-fitting-generators, $\mathfrak{m}_{\mathfrak{p}}$ được sinh bởi một phần tử tại mọi iđêan nguyên tố $\mathfrak{p} \neq \mathfrak{m}$, và cần hai phần tử tại $\mathfrak{m}$. Nó không bao giờ bằng $0$, vì $\operatorname{Fitt}_0 = 0$ nằm trong mọi iđêan nguyên tố.

Bổ đề Nakayama cũng tính được giá của một tích tensor.

::: corollary cor:lclz-support-tensor (Giá của một tích tensor)
Với các $A$-môđun hữu hạn sinh $M$ và $N$, ta có $\operatorname{Supp}(M \otimes_A N) = \operatorname{Supp} M \cap \operatorname{Supp} N$.
:::

::: proof
Theo A6, @thm:injf-localization-tensor, $(M \otimes_A N)_{\mathfrak{p}} \cong M_{\mathfrak{p}} \otimes_{A_{\mathfrak{p}}} N_{\mathfrak{p}}$. Đặt $k = k(\mathfrak{p})$. Lấy tích tensor với $k$ và dùng tính kết hợp của tích tensor, ta được $(M_{\mathfrak{p}} \otimes_{A_{\mathfrak{p}}} k) \otimes_k (N_{\mathfrak{p}} \otimes_{A_{\mathfrak{p}}} k)$, một tích tensor của hai không gian vectơ. Nó khác không đúng khi cả hai thừa số đều khác không. Theo @prop:lclz-generators, một thừa số bằng $0$ đúng khi môđun tương ứng bằng $0$ tại $\mathfrak{p}$, và điều tương tự đúng cho $M_{\mathfrak{p}} \otimes N_{\mathfrak{p}}$, một môđun hữu hạn sinh.
:::

::: lean cor:lclz-support-tensor
:::

Chẳng hạn $\mathbb{Z}/4 \otimes \mathbb{Z}/6 \cong \mathbb{Z}/2$, với giá $\{(2)\} = V(4) \cap V(6)$. Khi không hữu hạn sinh, điều này sai: $\mathbb{Q} \otimes \mathbb{Z}/2 = 0$, dù cả hai giá đều chứa $(2)$.

Cùng phép đếm đó chứng minh sự kiện cuối cùng của chương này. Một môđun xạ ảnh hữu hạn sinh trên một vành địa phương là tự do (A6, @prop:jrad-local-free). Vậy với một $A$-môđun xạ ảnh hữu hạn sinh $P$, mỗi $P_{\mathfrak{p}}$ là tự do có hạng $\dim_{k(\mathfrak{p})} P \otimes_A k(\mathfrak{p})$. Môđun xạ ảnh là tự do địa phương, và phần lỗi hay gặp trong @sec:lclz-local cho thấy tự do địa phương không nhất thiết là tự do.

::: pitfall
Một môđun có thể cần $j$ phần tử sinh tại mọi iđêan nguyên tố nhưng cần nhiều hơn $j$ phần tử sinh cho toàn bộ. Iđêan $(2, 1 + \sqrt{-5})$ của $\mathbb{Z}[\sqrt{-5}]$ được sinh bởi một phần tử tại mỗi iđêan nguyên tố, theo phần lỗi hay gặp trong @sec:lclz-local, nhưng nó không phải iđêan chính. Vậy các số đếm địa phương chỉ cho một cận dưới của số phần tử sinh của môđun.
:::

::: check chk:lclz-nakayama
1. Cho $M = \mathbb{Z}/4 \oplus \mathbb{Z}/6$. Tìm số phần tử sinh ít nhất của $M_{(2)}$, $M_{(3)}$ và $M_{(5)}$.
2. Tìm $\operatorname{Fitt}_0$ và $\operatorname{Fitt}_1$ của $M = \mathbb{Z}/4 \oplus \mathbb{Z}/6$, và so sánh với câu 1.
3. Cho $\mathfrak{m} = (x, y)$ trong $A = k[x, y]$. Iđêan $\mathfrak{m}A_{\mathfrak{m}}$ cần bao nhiêu phần tử sinh?
:::
