---
title: Các lỗi hay gặp
source: content/F1-proofs/12-lean-proofs/03-common-faults.md
source_hash: "6815ea4a"
translator: agent
reviewed_by: ""
---

Phần lớn các chứng minh sai đều sai theo một trong vài kiểu. Mục này liệt kê năm kiểu, mỗi kiểu kèm một ví dụ ngắn. Hãy học cách nhận ra chúng trong chứng minh của người khác, rồi trong các bản nháp của chính bạn. @fig:fault-gallery đặt năm lỗi cạnh nhau, mỗi lỗi kèm bước bị hỏng.

::: figure fig:fault-gallery {fig=f1-fault-gallery width=1.0}
Năm chứng minh sai, mỗi ô một chứng minh, với bước có lỗi được đánh dấu. (a) Chứng minh bắt đầu từ khẳng định. (b) Thiếu một trường hợp. (c) Hai lượng từ bị đổi chỗ. (d) Cả hai vế được chia cho một số bằng 0. (e) Chứng minh dùng chính khẳng định mà nó chứng minh.
:::

## Chứng minh mệnh đề đảo

Để chứng minh “nếu $P$ thì $Q$”, bạn bắt đầu từ $P$ và đi đến $Q$. Một lỗi hay gặp là bắt đầu từ $Q$ và đi đến $P$, hoặc bắt đầu từ khẳng định và đi đến một điều đúng.

::: pitfall pit:lp-converse (Bắt đầu từ khẳng định)
Khẳng định: với mọi số thực $a, b \geq 0$, $\frac{a + b}{2} \geq \sqrt{ab}$. Một chứng minh sai: “$\frac{a + b}{2} \geq \sqrt{ab}$, nên $(a + b)^2 \geq 4ab$, nên $a^2 - 2ab + b^2 \geq 0$, nên $(a - b)^2 \geq 0$, điều này đúng.” Chứng minh này chứng minh “nếu khẳng định đúng thì $(a - b)^2 \geq 0$”. Một kết luận đúng không nói gì về giả thiết: từ khẳng định sai $-1 = 1$, bình phương hai vế cho đẳng thức đúng $1 = 1$. Ở đây mỗi bước đều đảo ngược được, nên có một chứng minh đúng. Chứng minh đó bắt đầu từ $(a - b)^2 \geq 0$ và đi ngược lên chuỗi, và ở bước cuối nó dùng $a + b \geq 0$ để lấy căn bậc hai. Hãy viết nó theo thứ tự đó.
:::

## Thiếu một trường hợp

Một chứng minh chia trường hợp phải bao quát mọi trường hợp. Lỗi thường là một trường hợp mà người viết không nghĩ tới: số 0, một số âm, số nguyên tố 2, một tập rỗng.

::: pitfall pit:lp-missing-case (Một trường hợp bị quên)
Khẳng định: nếu $x < y$ thì $x^2 < y^2$. Một chứng minh sai: “Nhân $x < y$ với $x$ và với $y$, ta được $x^2 < xy < y^2$.” Nhân với một số âm thì bất đẳng thức đổi chiều, nên bước này cần $x > 0$ và $y > 0$. Thật ra khẳng định này sai: $-3 < 1$, nhưng $9 > 1$. Trường hợp bị thiếu đã cho ta một phản ví dụ. Mỗi lần bạn nhân hay chia một bất đẳng thức, hãy hỏi về dấu.
:::

## Lượng từ sai thứ tự

Chương 2 đã cho thấy $\forall x \, \exists y$ và $\exists y \, \forall x$ nói những điều khác nhau. Một chứng minh tìm được một $y$ cho mỗi $x$ thì đã chứng minh mệnh đề thứ nhất. Nó chưa chứng minh mệnh đề thứ hai, vì $y$ của nó phụ thuộc vào $x$.

::: pitfall pit:lp-quantifier-order (Một cách chọn phụ thuộc vào biến)
Khẳng định: có một số tự nhiên $m$ với $m > n$ với mọi $n$. Một chứng minh sai: “Cho $n \in \mathbb{N}$, và đặt $m = n + 1$. Khi đó $m > n$.” Chứng minh này chứng minh $\forall n \, \exists m \; m > n$. Khẳng định là $\exists m \, \forall n \; m > n$, và nó sai: $n = m$ là một phản ví dụ. Hãy để ý cụm từ “với mỗi” đứng trước việc chọn một đối tượng mà khẳng định nói là tồn tại một lần cho tất cả.
:::

## Chia cho 0

Chỉ được chia cho một số khi số đó khác 0. Giản ước một thừa số là một phép chia trá hình.

::: pitfall pit:lp-divide-zero (Giản ước một thừa số bằng 0)
Cho $a = b$. Khi đó $a^2 = ab$, nên $a^2 - b^2 = ab - b^2$, tức là $(a + b)(a - b) = b(a - b)$. Giản ước $a - b$ ta được $a + b = b$, nên $2b = b$, và với $b = 1$ thì $2 = 1$. Phép giản ước chia cho $a - b = 0$. Cùng lỗi đó ẩn trong câu “$x^2 = 4x$, nên $x = 4$”, câu này làm mất nghiệm $x = 0$. Trước khi giản ước, hãy chứng minh rằng thừa số khác 0, hoặc chia thành hai trường hợp “thừa số bằng 0” và “thừa số khác 0”.
:::

## Lập luận vòng quanh

Một chứng minh không được dùng chính khẳng định mà nó chứng minh, hay một sự kiện được chứng minh từ khẳng định đó. Lỗi này dễ thấy khi vòng ngắn, và khó thấy khi vòng dài.

::: pitfall pit:lp-circular (Dùng chính khẳng định)
Trong chứng minh của @prop:nat-add-comm, bước $n = 0$ cần $m + 0 = 0 + m$. Một chứng minh sai nói “$0 + m = m + 0$, vì phép cộng có tính giao hoán”. Đó chính là khẳng định. Chứng minh đúng dùng @lem:nq-add-left, bổ đề này được chứng minh trước, bằng phép quy nạp riêng của nó, không dùng tính giao hoán. Trong một phép quy nạp, cùng lỗi đó xuất hiện khi bước từ $k$ đến $k + 1$ dùng khẳng định cho $k + 1$, chứ không chỉ cho $k$.
:::

## Chứng minh bằng ví dụ

Còn một lỗi nữa hay gặp đến mức đáng được đặt tên, dù nó không nằm trong danh sách. Kiểm tra một khẳng định với một vài giá trị không chứng minh được nó với mọi giá trị. Số $n^2 + n + 41$ là số nguyên tố với $n = 0, 1, \dots, 39$, và không phải với $n = 40$ (@ex:pf-euler-fails). Ví dụ dùng để thử một khẳng định, và chúng là cách tốt nhất để tìm một phản ví dụ. Chúng chỉ chứng minh được các khẳng định về hữu hạn đối tượng, khi tất cả các đối tượng đó đều được kiểm tra. Tactic `decide` của Lean làm những phép kiểm tra như vậy, như @sec:paper-to-lean cho thấy.

::: check chk:lp-faults
1. Chứng minh sau mắc lỗi nào? “Khẳng định: nếu $n^2$ chẵn thì $n$ chẵn. Chứng minh: nếu $n$ chẵn thì $n = 2k$ và $n^2 = 4k^2$ là số chẵn.”
2. Hãy tìm trường hợp bị thiếu: “Mỗi số nguyên tố $p$ đều lẻ, vì một số chẵn $2k$ có ước 2.”
3. Mệnh đề “$\forall \varepsilon > 0 \; \exists \delta > 0 \; \delta < \varepsilon$” có đúng không? Còn “$\exists \delta > 0 \; \forall \varepsilon > 0 \; \delta < \varepsilon$” thì sao?
:::
