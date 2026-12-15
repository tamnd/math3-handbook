---
title: "Cắt lại mọi phần"
source: content/S5-fractions/03-equivalent/02-multiply-top-and-bottom.md
source_hash: "b756799c"
translator: agent
reviewed_by: ""
---

Làm sao ta tìm được các phân số bằng một phân số cho trước, mà không cần vẽ hình? Hãy nhìn @fig:equiv-cut-again. Dải giấy trên cùng cho thấy $\frac{3}{4}$. Ở dải giấy giữa, mỗi phần tư được cắt thành 2 miếng bằng nhau. Ở dải giấy dưới cùng, mỗi phần tư được cắt thành 3 miếng bằng nhau.

::: figure fig:equiv-cut-again {fig=s5-equiv-cut-again width=0.95}
Ba dải giấy cùng độ dài. Dải giấy trên cùng cho thấy $\frac{3}{4}$. Ở dải giấy giữa, mỗi phần tư được cắt thành 2 miếng, vậy nó cho thấy $\frac{6}{8}$. Ở dải giấy dưới cùng, mỗi phần tư được cắt thành 3 miếng, vậy nó cho thấy $\frac{9}{12}$. Các đường đậm là các đường cắt của các phần tư.
:::

Phần được tô màu không thay đổi. Ta chỉ cắt nó thành các miếng nhỏ hơn. Khi mỗi phần tư được cắt thành 2 miếng:

- cái nguyên có $4 \times 2 = 8$ miếng, vậy mẫu số được nhân với 2;
- phần được tô màu có $3 \times 2 = 6$ miếng, vậy tử số được nhân với 2.

Vậy $\frac{3}{4} = \frac{6}{8}$. Tương tự, khi mỗi phần tư được cắt thành 3 miếng, ta được $\frac{3 \times 3}{4 \times 3} = \frac{9}{12}$.

::: proposition prop:equiv-multiply (Nhân tử số và mẫu số với cùng một số)
Nếu bạn nhân tử số và mẫu số của một phân số với cùng một số tự nhiên khác 0, bạn được một phân số bằng phân số đã cho. Ví dụ, $\frac{2}{3} = \frac{2 \times 4}{3 \times 4} = \frac{8}{12}$.
:::

::: proof (Vì sao lại như vậy)
Hãy nhìn @fig:equiv-area-cut. Ở (a), một hình vuông được chia thành 3 phần bằng nhau, và 2 phần được tô màu. Đó là $\frac{2}{3}$. Ở (b), ta cắt mỗi phần trong 3 phần thành 4 miếng bằng nhau. Bây giờ hình vuông có $3 \times 4 = 12$ miếng bằng nhau, và phần được tô màu có $2 \times 4 = 8$ miếng trong số đó. Phần được tô màu vẫn như trước, vì việc cắt không thêm vào hay lấy đi thứ gì. Vậy $\frac{2}{3} = \frac{8}{12}$. Các đường cắt cũng có tác dụng như vậy với mọi phân số. Khi mỗi phần được cắt thành $k$ miếng bằng nhau, số tất cả các miếng và số miếng được tô màu đều được nhân với $k$.
:::

::: figure fig:equiv-area-cut {fig=s5-equiv-area-cut width=0.85}
(a) Một hình vuông được chia thành 3 phần bằng nhau, với 2 phần được tô màu: $\frac{2}{3}$. (b) Cùng hình vuông đó, với mỗi phần được cắt thành 4 miếng bằng nhau. Cùng phần đó được tô màu, và nó là 8 trong 12 miếng: $\frac{8}{12}$.
:::

::: example ex:equiv-family (Một họ phân số)
Hãy tìm bốn phân số bằng $\frac{2}{5}$. Nhân tử số và mẫu số với 2, với 3, với 4 và với 5:
$$\frac{2}{5} = \frac{4}{10} = \frac{6}{15} = \frac{8}{20} = \frac{10}{25}.$$
:::

::: example ex:equiv-missing (Tìm số còn thiếu)
Hãy điền vào ô trống: $\frac{3}{4} = \frac{\square}{20}$. Mẫu số 4 đã thành 20. Hãy hỏi: 4 nhân với mấy thì được 20? Đó là 5, vì $4 \times 5 = 20$. Vậy ta cũng nhân tử số với 5: $3 \times 5 = 15$. Câu trả lời là $\frac{3}{4} = \frac{15}{20}$.
:::

::: pitfall pit:equiv-add-same (Đừng cộng cùng một số)
Lan cộng 1 vào tử số và vào mẫu số của $\frac{1}{2}$, và được $\frac{2}{3}$. Nhưng $\frac{2}{3}$ lớn hơn $\frac{1}{2}$. Hãy nhìn một trục số chia theo phần ba: $\frac{2}{3}$ nằm bên phải điểm giữa. Cộng cùng một số không giữ nguyên lượng. Nhân với cùng một số thì giữ nguyên lượng, vì việc đó giống như cắt mọi phần thành các miếng bằng nhau.
:::

::: check chk:equiv-multiply
1. Hãy nhân tử số và mẫu số của $\frac{1}{3}$ với 5. Bạn được phân số nào?
2. Hãy điền vào ô trống: $\frac{2}{7} = \frac{\square}{21}$.
3. $\frac{3}{5} = \frac{4}{6}$ có đúng không? Hãy giải thích.
:::
