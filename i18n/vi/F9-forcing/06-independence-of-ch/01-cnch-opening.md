---
title: 'Hai số thực, một triệu số thực, $\omega_2$ số thực'
source: content/F9-forcing/06-independence-of-ch/01-cnch-opening.md
source_hash: "8a035465"
translator: agent
reviewed_by: ""
---

Xét các hàm bộ phận hữu hạn từ $2 \times \omega$ đến $2$. Một điều kiện như vậy quyết định hữu hạn ô trong một bảng có hai hàng. Ví dụ, đặt
$$ p = \{((0, 0), 1),\ ((0, 1), 0),\ ((1, 0), 1)\} . $$
Ở hàng $0$, ta biết hai ô đầu tiên, có giá trị $1$ và $0$. Ở hàng $1$, ta biết ô đầu tiên, có giá trị $1$. Cho đến đây hai hàng trùng nhau. Bây giờ thêm cặp $((1, 1), 1)$. Ta được một điều kiện mạnh hơn, và điều kiện này nói rằng hai hàng khác nhau ở cột $1$. (Nhắc lại rằng một điều kiện mạnh hơn là một hàm *lớn hơn*. Nó để ngỏ ít điều hơn, và trong thứ tự của poset nó là điều kiện *nhỏ hơn*.)

## Hai hàng, rồi nhiều hàng

Trong cả chương, $M$ là một mô hình bắc cầu đếm được của ZFC, trừ khi ta nói khác đi. Cho $G$ là một bộ lọc generic trên poset này đối với $M$. Poset này là $\operatorname{Fn}(2 \times \omega, 2)$, và nó thuộc $M$. Hàm $g = \bigcup G$ điền đầy cả bảng (@prop:fpos-generic-function). Ta ký hiệu hai hàng là $g_0$ và $g_1$. Điều ta đã làm với $p$, ta có thể làm với mỗi điều kiện. Điều kiện là hữu hạn, nên có một cột $n$ còn trống ở cả hai hàng. Tại cột đó, ta đặt $0$ vào hàng $0$ và đặt $1$ vào hàng $1$. Vậy tập các điều kiện làm cho hai hàng khác nhau là trù mật. Tập này thuộc $M$, và $G$ gặp nó. Do đó $g_0 \ne g_1$ trong $M[G]$.

Với một bảng có một triệu hàng, ta cần một tập trù mật cho mỗi cặp hàng. Có khoảng $5 \cdot 10^{11}$ tập như vậy, và $G$ gặp tất cả, vì $G$ gặp mỗi tập trù mật thuộc $M$. Lập luận này không phụ thuộc vào số hàng.

::: lemma lem:cnch-rows (Các số thực mới ở các hàng)
Cho $\kappa \in M$ là một bản số vô hạn của $M$. Cho $G$ là một bộ lọc generic trên $\operatorname{Fn}(\kappa \times \omega, 2)$ đối với $M$, đặt $g = \bigcup G$, và đặt $g_\alpha(n) = g(\alpha, n)$ với $\alpha < \kappa$ và $n \in \omega$.

1. Các số thực $g_\alpha$ với $\alpha < \kappa$ đôi một khác nhau.
2. Không có $g_\alpha$ nào thuộc $M$.

Vậy trong $M[G]$, ánh xạ $\alpha \mapsto g_\alpha$ là một đơn ánh từ $\kappa$ vào $2^\omega$.
:::

::: proof
*Phần 1.* Cho $\alpha \ne \beta$. Tập các điều kiện $p$ với $p(\alpha, n) \ne p(\beta, n)$ tại ít nhất một $n$ thuộc $M$. Tập này trù mật, vì ta có thể dùng một cột mà $p$ không quyết định gì. Vậy $G$ gặp tập này.

*Phần 2.* Cho $x \in 2^\omega$ thuộc $M$. Tập các điều kiện $p$ với $p(\alpha, n) \ne x(n)$ tại ít nhất một $n$ thuộc $M$, vì $M$ chứa $x$. Tập này trù mật: lấy một $n$ mà $p(\alpha, n)$ chưa được quyết định, và thêm giá trị $1 - x(n)$. Vậy $G$ gặp tập này, và $g_\alpha \ne x$.

Hàm $g$ thuộc $M[G]$, và $M[G]$ là một mô hình của ZFC. Vậy ánh xạ $\alpha \mapsto g_\alpha$ thuộc $M[G]$.
:::

@fig:cnch-opening ở đầu chương cho thấy bảng này và một điều kiện.

## Quá nhiều số thực đối với CH?

[[continuum-hypothesis|Giả thuyết continuum]] nói rằng $2^{\aleph_0} = \aleph_1$: mỗi tập vô hạn các số thực có cùng lực lượng với $\omega$ hoặc có cùng lực lượng với cả đường thẳng. Để làm cho giả thuyết này sai, ta muốn có $\aleph_2$ số thực khác nhau. Vậy ta lấy $\kappa = \omega_2^M$, số thứ tự mà $M$ gọi là $\omega_2$. Theo bổ đề trên, $M[G]$ có một đơn ánh từ $\omega_2^M$ vào tập các số thực của nó. Nếu $\omega_2^M$ cũng là bản số không đếm được thứ hai *trong* $M[G]$, thì
$$ 2^{\aleph_0} \ge \aleph_2 \quad \text{đúng trong } M[G], $$
và CH sai trong mô hình này.

Mối nguy hiểm nằm ở từ “nếu”. Tập $\omega_2^M$ là một số thứ tự. Là một bản số có nghĩa là *không có* ánh xạ thuộc một loại nhất định, mà $M[G]$ có nhiều ánh xạ hơn $M$. Một ánh xạ mới có thể đi từ $\omega$ lên $\omega_1^M$. Khi đó $\omega_2^M$ không vượt quá $\omega_1^{M[G]}$, và ta không chứng minh được gì về CH.

Đây không phải là một nỗi lo vô cớ. Poset $\operatorname{Fn}(\omega, \omega_1^M)$ cho một ánh xạ $g$ từ $\omega$ lên $\omega_1^M$, và trong mở rộng của nó, $\omega_1^M$ là một số thứ tự đếm được. Poset này khác poset của ta ở chỗ nào? Hãy xem những câu hỏi mà một người trong $M$ có thể đặt ra.

- Với $\operatorname{Fn}(\omega, \omega_1^M)$, hãy hỏi: “$g(0)$ bằng bao nhiêu?” Các điều kiện $\{(0, \alpha)\}$ với $\alpha < \omega_1^M$ cho $\aleph_1$ câu trả lời khác nhau, và hai điều kiện bất kỳ trong số đó không tương thích.
- Với $\operatorname{Fn}(\kappa \times \omega, 2)$, hãy hỏi: “$g(5, 0)$ bằng bao nhiêu?” Có hai câu trả lời. Hãy hỏi: “hàng $5$ có số $1$ đầu tiên ở cột nào?” Có đếm được câu trả lời.

Các câu trả lời khác nhau đến từ các điều kiện không tương thích. Vậy số câu trả lời không vượt quá số phần tử của một phản xích. Từ đó ta có mục tiêu cho hai mục tiếp theo:

- trong Mục 6.2, ta chỉ ra rằng mọi phản xích của $\operatorname{Fn}(\kappa \times \omega, 2)$ thuộc $M$ là đếm được trong $M$, với mỗi $\kappa$;
- trong Mục 6.3, ta chỉ ra rằng với một poset như vậy, mỗi bản số vẫn là một bản số.

::: pitfall
Đừng nói rằng “$\kappa$ lớn trong $M$, nên ta thêm không đếm được số thực vào $M$”. Nhìn từ bên ngoài, $\kappa$ là một số thứ tự đếm được, vì $M$ là một tập đếm được, và do đó $M[G]$ chỉ có đếm được số thực. Phát biểu “$2^{\aleph_0} \ge \aleph_2$” là một phát biểu *trong* $M[G]$. Nó nói rằng $M[G]$ không chứa ánh xạ nào từ $\omega_1$ của mô hình này lên tập các số thực của mô hình này.
:::

::: check chk:cnch-opening
1. Cho $p$ là điều kiện ở đầu mục này. Có bao nhiêu điều kiện có bốn phần tử mở rộng $p$, chỉ dùng các cột $0$, $1$ và $2$, và làm cho hai hàng khác nhau?
2. Với $\kappa$ hàng, chỉ ra rằng mỗi dãy hữu hạn các số không và số một là đoạn đầu của một hàng $g_\alpha$ nào đó.
3. Nêu một câu hỏi về hàm $g$ của $\operatorname{Fn}(\kappa \times \omega, 2)$ có đúng bốn câu trả lời, và cho bốn điều kiện ứng với chúng.
4. Trong các phát biểu sau, phát biểu nào đúng: $\omega_1^M \le \omega_1^{M[G]}$ với mỗi poset; $\omega_1^M = \omega_1^{M[G]}$ với mỗi poset; $\omega_2^M$ là một tập đếm được trong $\mathbf{V}$?
:::
