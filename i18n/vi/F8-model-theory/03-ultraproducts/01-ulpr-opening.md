---
title: "Một trường được làm từ mọi trường nguyên tố"
source: content/F8-model-theory/03-ultraproducts/01-ulpr-opening.md
source_hash: "443a1552"
translator: agent
reviewed_by: ""
---

Mỗi số nguyên tố $p$ cho một trường hữu hạn $\mathbb{F}_p$. Mục này làm ra một trường từ tất cả các trường ấy, và hỏi những câu nào đúng trong trường này.

## Một phần dư cho mỗi số nguyên tố

Gọi $P$ là tập các số nguyên tố, và cho $U$ là một siêu lọc trên $P$ không phải là siêu lọc chính. F2 định nghĩa siêu lọc trên một tập qua đại số Boole của các tập con, còn F3 định nghĩa siêu lọc như một lọc (@def:club-ultrafilter). Cả hai có cùng một nghĩa: một tập $U$ gồm các tập con của $P$, không chứa $\emptyset$, đóng đối với giao hữu hạn và đối với việc lấy tập lớn hơn, và chứa $S$ hoặc $P \setminus S$ với mỗi $S \subseteq P$. Một siêu lọc không chính như vậy tồn tại trên mỗi tập vô hạn (@thm:club-ultrafilter-exists). Vì $U$ không phải là siêu lọc chính, $U$ không chứa tập hữu hạn nào, nên $U$ chứa mỗi tập có phần bù hữu hạn.

Một phát biểu đúng *với hầu hết $p$ theo $U$* nếu tập các số nguyên tố làm cho phát biểu ấy đúng nằm trong $U$. Đặt
$$ \mathbb{K} = \prod_{p \in P} \mathbb{F}_p / U . $$
Một phần tử của $\mathbb{K}$ là lớp $[a]$ của một hàm $a$ trên $P$ sao cho $a(p) \in \mathbb{F}_p$ với mỗi $p$. Hai hàm $a$ và $b$ có cùng một lớp nếu $a(p) = b(p)$ với hầu hết $p$ theo $U$. Ta cộng và nhân các lớp tại từng số nguyên tố: $[a] + [b] = [a + b]$ và $[a] \cdot [b] = [a \cdot b]$.

::: example ex:ulpr-five-entries (Tổng của hai lớp, với năm giá trị)
Đặt $a(p) = n$ nếu $p$ là số nguyên tố đứng thứ $n$ trong danh sách $2, 3, 5, 7, 11, \dots$, và đặt $b(p) = p - 1$, cả hai lấy theo môđun $p$. Năm giá trị đầu tiên như sau.

| $p$ | 2 | 3 | 5 | 7 | 11 |
| --- | --- | --- | --- | --- | --- |
| $a(p)$ | 1 | 2 | 3 | 4 | 5 |
| $b(p)$ | 1 | 2 | 4 | 6 | 10 |
| $a(p) + b(p)$ | 0 | 1 | 2 | 3 | 4 |
| $a(p) \cdot b(p)$ | 1 | 1 | 2 | 3 | 6 |

Ở đây $[b] = -1$, vì $b(p) + 1 = 0$ với mỗi $p$. Vậy dòng thứ ba cho $[a] - 1$ và dòng thứ tư cho $-[a]$. Nếu ta thay ba giá trị đầu tiên của $a$ bằng $0$, thì ba giá trị đầu tiên của tổng đổi thành $1, 2, 4$. Lớp của tổng vẫn như cũ, vì chỉ có hữu hạn giá trị thay đổi.

Phần tử $[a]$ không phải là số nguyên: với một số nguyên $m$, đẳng thức $a(p) = m$ trong $\mathbb{F}_p$ chỉ đúng với hữu hạn $p$. Thật vậy, ta có $0 < n < p$ với số nguyên tố $p$ đứng thứ $n$. Nếu $p > \lvert m \rvert$, thì $n = m$ hoặc $n = p + m$. Trường hợp thứ nhất xảy ra với nhiều nhất một $p$. Trường hợp thứ hai nói rằng $p - n = -m$, và đẳng thức này xảy ra với hữu hạn $p$, vì hiệu $p - n$ tăng ít nhất 1 từ mỗi số nguyên tố lẻ sang số nguyên tố tiếp theo.
:::

## Những gì đúng trong trường mới

Theo định lý Łoś (@thm:lsk-los), một câu $\sigma$ đúng trong $\mathbb{K}$ khi và chỉ khi tập $\{p \in P : \mathbb{F}_p \models \sigma\}$ nằm trong $U$. Nói riêng, câu $\sigma$ đúng trong $\mathbb{K}$ nếu $\sigma$ đúng trong $\mathbb{F}_p$ với mọi $p$ trừ hữu hạn $p$.

::: example ex:ulpr-characteristic (Đặc số không)
Các tiên đề của trường là hữu hạn câu trong ngôn ngữ $\{0, 1, +, -, \cdot\}$ của các vành. Chúng đúng trong mỗi $\mathbb{F}_p$, nên $\mathbb{K}$ là một trường.

Câu $\exists x \, (x \cdot (1 + 1) = 1)$ sai trong $\mathbb{F}_2$ và đúng trong mỗi $\mathbb{F}_p$ khác. Vậy câu ấy đúng trong $\mathbb{K}$: phần tử $1 + 1$ có nghịch đảo. Nghịch đảo này là danh sách $h$ của @fig:ulpr-opening. Tương tự, cho $q$ là một số nguyên tố, và gọi $\chi_q$ là câu nói rằng tổng của $q$ số hạng $1$ bằng $0$. Câu này đúng trong $\mathbb{F}_q$ và không đúng trong $\mathbb{F}_p$ nào khác. Tập $\{q\}$ không nằm trong $U$, nên $\chi_q$ sai trong $\mathbb{K}$. Khẳng định này đúng với mỗi $q$, nên $\mathbb{K}$ có đặc số 0, và $\mathbb{K}$ chứa trường $\mathbb{Q}$.
:::

Như vậy một trường đặc số 0 có thể thỏa mãn mỗi câu mà mọi trường hữu hạn đều thỏa mãn. Chẳng hạn, một trường hữu hạn có đúng một mở rộng ở mỗi bậc, sai khác một đẳng cấu, và Mục 3.7 viết tính chất này thành một danh sách các câu. Vậy $\mathbb{K}$ có đúng một mở rộng ở mỗi bậc. Trường $\mathbb{Q}$ thì khác: trường này có vô hạn mở rộng bậc 2.

## Một câu phụ thuộc vào siêu lọc

Phần tử $-1$ có là số chính phương trong $\mathbb{K}$ không? Trong $\mathbb{F}_p$ câu trả lời thay đổi theo $p$, như ở @fig:ulpr-squares.

::: figure fig:ulpr-squares {fig=f8-ulpr-squares width=0.9}
Các số nguyên tố nhỏ hơn 60. Các ô được tô màu chứa những số nguyên tố $p$ mà $-1$ là số chính phương trong $\mathbb{F}_p$: số nguyên tố 2 và các số nguyên tố có dạng $4k + 1$. Các ô rỗng chứa các số nguyên tố có dạng $4k + 3$. Cả hai loại đều kéo dài vô tận, và hình vẽ không cho biết loại nào nằm trong $U$.
:::

::: proposition prop:ulpr-minus-one (Căn bậc hai của $-1$)
1. Phần tử $-1$ là số chính phương trong $\mathbb{F}_p$ khi và chỉ khi $p = 2$ hoặc $p$ có dạng $4k + 1$.
2. Tập $S$ các số nguyên tố này và phần bù của $S$ trong $P$ đều vô hạn.
3. Có các siêu lọc không chính $U$ và $V$ trên $P$ sao cho $-1$ là số chính phương trong $\prod_p \mathbb{F}_p / U$ và không phải là số chính phương trong $\prod_p \mathbb{F}_p / V$.
:::

::: proof
1. Trong $\mathbb{F}_2$, ta có $-1 = 1 = 1^2$. Giả sử $p$ lẻ. Nhóm $\mathbb{F}_p^\times$ là nhóm cyclic có cấp chẵn $p - 1$ (@prop:ffld-generators), và $-1$ là phần tử duy nhất có cấp 2 của nhóm này. Nếu $s^2 = -1$, thì $s$ có cấp 4, nên 4 chia hết $p - 1$. Ngược lại, giả sử $p = 4k + 1$ và cho $g$ là một phần tử sinh. Khi đó $g^{2k}$ có cấp 2, nên $(g^k)^2 = -1$.
2. Cho $n \geq 2$. Số $(n!)^2 + 1$ có một ước nguyên tố $p$. Khi đó $p > n$, và $n!$ là một căn bậc hai của $-1$ theo môđun $p$, nên $p \in S$. Số $4 \cdot n! - 1$ là số lẻ. Nếu mọi ước nguyên tố của số này có dạng $4k + 1$, thì tích của chúng cũng có dạng ấy, nhưng $4 \cdot n! - 1$ có dạng $4k + 3$. Vậy số này có một ước nguyên tố $p$ dạng $4k + 3$, và $p > n$. Vì $n$ là tùy ý, cả hai tập đều vô hạn.
3. Gọi $\mathcal{X}$ là họ gồm $S$ và mọi tập con của $P$ có phần bù hữu hạn. Giao của hữu hạn phần tử của $\mathcal{X}$ chứa tập $S$ bỏ đi hữu hạn điểm, nên giao ấy không rỗng. Theo @lem:lsk-fip, có một siêu lọc $U \supseteq \mathcal{X}$. Siêu lọc $U$ chứa phần bù của mỗi điểm, nên $U$ không phải là siêu lọc chính. Theo định lý Łoś và $S \in U$, câu $\exists x \, (x \cdot x + 1 = 0)$ đúng trong siêu tích. Cùng lập luận ấy với $P \setminus S$ thay cho $S$ cho ta $V$.
:::

::: lean prop:ulpr-minus-one
:::

Vậy cụm từ “siêu tích của mọi $\mathbb{F}_p$” không có nghĩa nếu không nêu $U$, và hai trường ở phần 3 không đẳng cấu với nhau. Chứng minh rằng $U$ tồn tại dùng tiên đề chọn, và chứng minh ấy không cho quy tắc nào quyết định được, với mỗi tập số nguyên tố, tập ấy có nằm trong $U$ hay không.

::: pitfall pit:ulpr-infinite-not-large (Một tập vô hạn không nhất thiết lớn)
Một câu đúng trong vô hạn $\mathbb{F}_p$ không nhất thiết đúng trong $\mathbb{K}$. Với $U$ không chính, “với mọi $p$ trừ hữu hạn $p$” là điều kiện đủ, và “với vô hạn $p$” là điều kiện cần. Ở khoảng giữa hai điều kiện ấy, siêu lọc quyết định.
:::

::: check chk:ulpr-opening
1. Đặt $a(p) = 1$ với $p < 100$ và $a(p) = 0$ với $p > 100$. Lớp $[a]$ là phần tử nào của $\mathbb{K}$?
2. Phương trình $x^2 = -1$ có thể có bao nhiêu nghiệm trong $\mathbb{K}$?
3. Cho $W$ là siêu lọc chính của số nguyên tố 5. Siêu tích $\prod_p \mathbb{F}_p / W$ là trường nào? Phần tử $-1$ có là số chính phương trong trường này không?
:::
