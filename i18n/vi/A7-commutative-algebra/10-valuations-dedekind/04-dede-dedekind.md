---
title: "Miền Dedekind"
source: content/A7-commutative-algebra/10-valuations-dedekind/04-dede-dedekind.md
source_hash: "6e2f046c"
translator: agent
reviewed_by: ""
---

Vành tọa độ của một đường cong afin không có điểm kỳ dị và một vành các số nguyên đại số có chung ba tính chất. Bây giờ ta lấy chúng làm tiên đề.

::: definition def:dede-dedekind (Miền Dedekind)
Một **miền Dedekind** là một miền nguyên Noether đóng nguyên có số chiều không quá $1$.
:::

::: lean def:dede-dedekind
:::

Số chiều không quá $1$ nghĩa là mọi iđêan nguyên tố khác không đều tối đại. Một trường là một miền Dedekind có số chiều $0$. Một số sách loại các trường ra, và Chương 5 nghĩ đến trường hợp số chiều $1$ khi nó gọi tên các vành này. Ta nhận cả các trường, để các địa phương hóa và các trường hợp tầm thường không cần thêm lời nào. Khi một phát biểu cần một iđêan nguyên tố khác không, ta sẽ nói rõ.

::: example ex:dede-dedekind (Các vành là miền Dedekind và các vành không phải)
- Mọi miền iđêan chính là miền Dedekind. Nó là vành Noether, và nó là một miền phân tích duy nhất (A4, @thm:ufd-pid-ufd), nên nó đóng nguyên theo @prop:intx-ufd-normal. Một iđêan nguyên tố khác không được sinh bởi một phần tử nguyên tố, nên nó tối đại (A4, @prop:ufd-pid-irreducible-maximal). Vậy $\mathbb{Z}$, $\mathbb{Z}[i]$, $k[x]$ và mọi DVR là miền Dedekind.
- Vành $\mathbb{Z}[\sqrt{-5}]$ là một miền Dedekind và không phải là một miền iđêan chính. Nó là một vành thương của $\mathbb{Z}[x]$, nên nó là vành Noether. Nó đóng nguyên theo @prop:intx-quadratic, vì $-5 \equiv 3 \pmod 4$. Nó nguyên trên $\mathbb{Z}$, nên nó có số chiều $1$ theo @cor:intx-dimension.
- Các vành $\mathbb{Z}[\sqrt{-3}]$ và $k[x^2, x^3]$ là vành Noether có số chiều $1$ và không đóng nguyên. Vành $k[x, y]$ là vành Noether đóng nguyên, có số chiều ít nhất là $2$. Cả ba đều không phải là miền Dedekind.
:::

::: proposition prop:dede-local (Miền Dedekind là DVR tại từng địa phương)
Cho $A$ là một miền nguyên Noether. Khi đó $A$ là một miền Dedekind khi và chỉ khi $A_{\mathfrak{p}}$ là một vành định giá rời rạc với mọi iđêan nguyên tố khác không $\mathfrak{p}$ của $A$.
:::

::: proof
Cho $A$ là miền Dedekind và $\mathfrak{p} \ne 0$ là một iđêan nguyên tố. Vành $A_{\mathfrak{p}}$ là một miền nguyên địa phương. Nó là vành Noether theo @prop:lclz-noetherian và đóng nguyên theo @prop:intx-normal-local. Theo @prop:lclz-height, số chiều của nó là độ cao của $\mathfrak{p}$, và độ cao này là $1$ vì $0 \subset \mathfrak{p}$ và $\dim A \le 1$. Vậy nó là một DVR theo @thm:dede-dvr.

Ngược lại, cho mọi $A_{\mathfrak{p}}$ như vậy là một DVR. Một trường thỏa định nghĩa, nên cho $A$ không phải là trường. Một DVR có số chiều $1$ (@sec:dede-dvr). Theo @prop:lclz-height, mọi iđêan nguyên tố khác không của $A$ có độ cao $1$, nên $\dim A = 1$. Mọi iđêan tối đại $\mathfrak{m}$ đều khác không, nên $A_{\mathfrak{m}}$ là một DVR và đóng nguyên. Theo @prop:intx-normal-local, $A$ đóng nguyên.
:::

::: lean prop:dede-local
:::

Với một trường, điều kiện này là rỗng, và cả hai vế đều đúng. Cho $A$ là một miền Dedekind có trường các thương $K$. Khi đó mỗi iđêan nguyên tố khác không $\mathfrak{p}$ cho một định giá rời rạc $v_{\mathfrak{p}}$ trên $K$, là định giá có vành $A_{\mathfrak{p}}$ (@fig:dede-local). Với $A = \mathbb{Z}$, đó là $v_p$, còn với $A = k[x]$ và $\mathfrak{p} = (x - c)$, đó là cấp triệt tiêu tại $c$. Các số mũ của @sec:dede-opening là $v_P$, $v_Q$ và $v_{Q'}$. Một phần tử $\alpha \in K$ nằm trong $A$ đúng khi $v_{\mathfrak{p}}(\alpha) \ge 0$ với mọi iđêan nguyên tố khác không $\mathfrak{p}$. Thật vậy, giả sử $\alpha \in A_{\mathfrak{m}}$ với mọi iđêan tối đại $\mathfrak{m}$. Khi đó iđêan $\{s \in A : s\alpha \in A\}$ không nằm trong iđêan tối đại nào, nên nó chứa $1$.

::: figure fig:dede-local {fig=a7-dede-local width=0.95}
Phổ của miền Dedekind $\mathbb{Z}[\sqrt{-5}]$. Mỗi điểm tô đặc là một iđêan tối đại, và điểm rỗng là iđêan nguyên tố $0$. Phía trên các điểm $P$, $Q$, $Q'$ và $(\sqrt{-5})$ là vành địa phương cùng định giá của nó và một phần tử đơn trị hóa. Tại $P$, $Q$ và $Q'$, phần tử đơn trị hóa không sinh ra iđêan đó trong chính vành này.
:::

## Vành các số nguyên

Các miền Dedekind mới đến từ các miền đã có qua các mở rộng trường hữu hạn.

::: proposition prop:dede-closure (Bao đóng nguyên của một miền Dedekind)
Cho $A$ là một miền Dedekind có trường các thương $K$, cho $L/K$ là một mở rộng tách được hữu hạn, và cho $B$ là bao đóng nguyên của $A$ trong $L$. Khi đó $B$ là một miền Dedekind có trường các thương $L$, và $B$ là một $A$-môđun hữu hạn sinh.
:::

::: proof
Theo @thm:intx-finite-closure, $B$ là một $A$-môđun hữu hạn sinh và là một vành Noether. Theo @lem:intx-denominators, mỗi $y \in L$ có dạng $b/a$ với $b \in B$ và $a \in A$ khác không, nên $L$ là trường các thương của $B$. Một phần tử của $L$ nguyên trên $B$ thì nguyên trên $A$ theo phần 4 của @prop:intx-tower, nên nó nằm trong $B$. Do đó $B$ đóng nguyên. Theo @cor:intx-dimension, $\dim B = \dim A \le 1$.
:::

::: lean prop:dede-closure
:::

Với $A = \mathbb{Z}$, điều này chứng minh điều Chương 5 đã báo trước: vành các số nguyên $\mathcal{O}_L$ của mọi trường số $L$ là một miền Dedekind. Với $A = k[x]$, nó cho vành tọa độ của nhiều đường cong (@exr:dede-hyperelliptic).

::: remark rem:dede-inseparable (Các mở rộng không tách được)
Chứng minh trên chỉ dùng tính tách được thông qua @thm:intx-finite-closure. Với một mở rộng hữu hạn $L/K$ bất kỳ, trong đó $A$ không phải là trường, chọn $b_1, \dots, b_n \in B$ sinh ra $L$ trên $K$. Vành $A' = A[b_1, \dots, b_n]$ là một $A$-môđun hữu hạn sinh. Vậy nó là một miền nguyên Noether có số chiều $1$ với trường các thương $L$, và $B$ là bao đóng nguyên của nó. Định lý của Krull và Akizuki, mà ta không chứng minh và chỉ dùng trong nhận xét này, nói rằng bao đóng nguyên của một miền nguyên Noether có số chiều $1$ là vành Noether có số chiều $1$ [@swansonhuneke2006, Theorem 4.9.2]. Vậy $B$ là một miền Dedekind. Khi không có tính tách được, $B$ không nhất thiết là một $A$-môđun hữu hạn sinh.
:::

::: check chk:dede-dedekind
1. Những vành nào trong $\mathbb{Q}$, $\mathbb{Z}[1/6]$, $\mathbb{Z}[\sqrt 5]$, $\mathbb{Z}[\sqrt 6]$ và $\mathbb{Z}[x]$ là miền Dedekind?
2. Trong $\mathbb{Z}[\sqrt{-5}]$, tìm $v_{\mathfrak{p}}(10)$ với $\mathfrak{p} = P$ và với $\mathfrak{p} = (\sqrt{-5})$.
3. Cho $A$ là một miền Dedekind và $S \subset A$ là một tập nhân với $0 \notin S$. Vì sao $S^{-1}A$ là một miền Dedekind?
:::
