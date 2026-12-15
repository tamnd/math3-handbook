---
title: Phản ví dụ
source: content/F1-proofs/03-proofs/06-counterexamples.md
source_hash: "a765f497"
translator: agent
reviewed_by: ""
---

Một người bạn nói: “Mọi số lẻ đều là số nguyên tố.” Bạn đáp: “Thế còn 9 thì sao?” Câu trả lời của bạn giải quyết xong vấn đề. Số 9 là số lẻ, và $9 = 3 \cdot 3$ không phải là số nguyên tố. Chỉ một đối tượng như vậy là đủ để chỉ ra rằng một mệnh đề “với mọi” là sai.

Lý do là quy tắc đổi lượng từ ở @sec:negating-quantifiers. Phủ định của $\forall x \, P(x)$ là $\exists x \, \neg P(x)$. Để chứng minh một mệnh đề có “tồn tại”, bạn đưa ra một nhân chứng. Vậy để bác bỏ $\forall x \, P(x)$, bạn đưa ra một đối tượng $a$ sao cho $P(a)$ sai. Một đối tượng như vậy là một phản ví dụ.

Với một mệnh đề có dạng “với mọi $x$, nếu $P(x)$ thì $Q(x)$”, phủ định là “có một $x$ sao cho $P(x)$ và không $Q(x)$”. Vậy một phản ví dụ phải thỏa giả thiết và không thỏa kết luận. Với “mọi số lẻ đều là số nguyên tố”, số 9 là số lẻ và không phải là số nguyên tố. Số 4 không phải là phản ví dụ: nó không phải là số nguyên tố, nhưng nó cũng không phải là số lẻ.

::: example ex:pf-simple-counterexamples (Ba khẳng định sai)
1. “Với mỗi số thực $x$, $x^2 \ge x$.” Sai: với $x = \frac12$ ta được $x^2 = \frac14 < \frac12$.
2. “Nếu $mn$ chẵn thì $m$ và $n$ đều chẵn.” Sai: $m = 2$ và $n = 3$ cho $mn = 6$, là số chẵn, nhưng 3 là số lẻ.
3. “Với mọi số thực $a$ và $b$, $\sqrt{a^2 + b^2} = a + b$.” Sai: $a = 3$ và $b = 4$ cho $\sqrt{25} = 5 \ne 7$.
:::

## Một công thức đúng bốn mươi lần

Hãy xét các số $n^2 + n + 41$ với $n = 0, 1, 2, \dots$:
$$ 41, \; 43, \; 47, \; 53, \; 61, \; 71, \; 83, \; 97, \; 113, \; 131, \dots $$
Tất cả đều là số nguyên tố. Công thức tiếp tục cho số nguyên tố với mỗi $n$ đến 39. @fig:pf-euler vẽ các giá trị này. Sau bốn mươi lần thành công liên tiếp, ta dễ muốn nói rằng $n^2 + n + 41$ là số nguyên tố với mọi số tự nhiên $n$.

::: figure fig:pf-euler {fig=f1-euler-polynomial width=0.9}
Các giá trị của $n^2 + n + 41$ với $n$ từ 0 đến 40. Bốn mươi giá trị đầu tiên là số nguyên tố. Giá trị cuối cùng, ứng với $n = 40$, là $1681 = 41 \cdot 41$.
:::

::: example ex:pf-euler-fails (Công thức thất bại tại 40)
Khẳng định: với mỗi số tự nhiên $n$, số $n^2 + n + 41$ là số nguyên tố. Khẳng định này sai.

Với $n = 40$ ta được $40^2 + 40 + 41 = 40 \cdot 41 + 41 = 41 \cdot 41$. Vậy $n = 40$ là một phản ví dụ. Bạn cũng có thể thấy một phản ví dụ mà không cần tính: với $n = 41$, mỗi số hạng trong ba số hạng đều là bội của 41, nên tổng bằng $41 \cdot 43$.
:::

Ví dụ này là một lời cảnh báo về phần mở đầu của chương. Bốn mươi lần kiểm tra không chứng minh được khẳng định, và một triệu lần kiểm tra cũng không chứng minh được một khẳng định về mọi số. Các lần kiểm tra có thể tìm ra một phản ví dụ, và có thể gợi ra một phỏng đoán. Chỉ một chứng minh mới xác nhận được một phỏng đoán về vô số đối tượng.

## Cách tìm một phản ví dụ

Khi bạn không biết một khẳng định có đúng hay không, hãy tìm đồng thời một phản ví dụ và một chứng minh. Mỗi lần thử thất bại ở hướng này dạy bạn điều gì đó về hướng kia. Sau đây là những chỗ nên tìm trước:

1. các số nhỏ: 0, 1, 2 và $-1$;
2. các số thuộc một loại đặc biệt: phân số giữa 0 và 1, số âm, số chính phương và số nguyên tố;
3. biên của giả thiết: nếu khẳng định nói $x > 0$, hãy thử $x$ gần 0.

::: pitfall pit:pf-counterexample-check (Hãy kiểm tra cả hai phần)
Một phản ví dụ cho “với mọi $x$, nếu $P(x)$ thì $Q(x)$” phải làm cho $P(x)$ đúng và $Q(x)$ sai. Một đối tượng không thỏa giả thiết không cho bạn biết gì. Ngoài ra, một ví dụ mà khẳng định đúng không chứng minh được khẳng định: một ví dụ có thể bác bỏ một mệnh đề “với mọi”, nhưng không thể chứng minh nó.
:::

Để bác bỏ một mệnh đề có “tồn tại”, một đối tượng là không đủ. Phủ định của $\exists x \, P(x)$ là $\forall x \, \neg P(x)$, nên bạn phải chứng minh rằng mọi đối tượng đều không thỏa, bằng một chứng minh theo cách thông thường.

::: check chk:pf-counterexamples
1. Hãy đưa ra một phản ví dụ cho “với mọi số thực $a$ và $b$, nếu $a^2 = b^2$ thì $a = b$”.
2. 4 có phải là một phản ví dụ cho “nếu $n$ là số nguyên tố thì $n$ lẻ” không? Hãy tìm một phản ví dụ.
3. Mệnh đề “có một số tự nhiên $n$ sao cho $n^2 + n + 41$ không phải là số nguyên tố” có đúng không? Bạn chứng minh nó thế nào?
:::
