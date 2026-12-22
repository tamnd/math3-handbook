---
title: Bài tập
source: content/P1-probability/02-conditional-probability/exercises.md
source_hash: "2eedf42c"
translator: agent
reviewed_by: ""
---

::: exercise exr:cp-urn-draws {level=1}
Một hộp có 4 quả cầu đỏ và 6 quả cầu xanh. Bạn lần lượt rút hai quả cầu, không hoàn lại.

1. Tìm xác suất để quả thứ hai màu đỏ, biết rằng quả thứ nhất màu đỏ.
2. Tìm xác suất để cả hai quả đều màu đỏ.
3. Tìm xác suất để quả thứ hai màu đỏ. Hãy dùng công thức xác suất toàn phần theo màu của quả thứ nhất.
4. Tìm xác suất để quả thứ nhất màu đỏ, biết rằng quả thứ hai màu đỏ. So sánh với đáp số của phần 1.
:::

::: exercise exr:cp-cards-given {level=1}
Bạn rút hai lá bài từ một cỗ bài 52 lá đã xáo, trong đó có 4 lá át.

1. Tìm xác suất để cả hai lá đều là át, biết rằng ít nhất một lá là át.
2. Tìm xác suất để cả hai lá đều là át, biết rằng lá thứ nhất là át bích.

Hãy giải thích bằng lời vì sao hai đáp số không bằng nhau. So sánh với @ex:cp-two-children.
:::

::: exercise exr:cp-dice-sum {level=1}
Bạn gieo hai con xúc xắc cân đối. Tìm xác suất để ít nhất một con ra mặt 6, biết rằng tổng bằng 8. Sau đó tìm xác suất để tổng bằng 8, biết rằng ít nhất một con ra mặt 6.
:::

::: exercise exr:cp-independent-check {level=1}
Các biến cố $A$ và $B$ có $\mathbb{P}(A) = 0.3$, $\mathbb{P}(B) = 0.5$ và $\mathbb{P}(A \cup B) = 0.65$. Hỏi $A$ và $B$ có độc lập không? Tìm $\mathbb{P}(A \mid B^c)$.
:::

::: exercise exr:cp-disjoint-not-independent {level=1}
1. Cho $A$ và $B$ là hai biến cố rời nhau với $\mathbb{P}(A) > 0$ và $\mathbb{P}(B) > 0$. Chứng minh rằng $A$ và $B$ không độc lập.
2. Cho $A$ là một biến cố với $\mathbb{P}(A) = 0$ hoặc $\mathbb{P}(A) = 1$. Chứng minh rằng $A$ độc lập với mọi biến cố $B$.
:::

::: exercise exr:cp-test-bayes {level=2}
Một bệnh hiếm gặp ở 5 trên 1000 người. Một xét nghiệm phát hiện bệnh ở 98 phần trăm số người mắc bệnh, và cho kết quả dương tính giả ở 3 phần trăm số người không mắc bệnh.

1. Tìm xác suất để một người có xét nghiệm dương tính mắc bệnh. Vẽ cây của @fig:cp-bayes-tree với các số liệu này.
2. Người đó làm thêm một xét nghiệm cùng loại, và kết quả cũng dương tính. Giả sử rằng, khi đã biết tình trạng sức khỏe của người đó, hai kết quả độc lập. Bây giờ tìm xác suất để người đó mắc bệnh.
3. Giải thích vì sao đáp số thứ hai chính là đáp số của phần 1 khi lấy đáp số thứ nhất làm xác suất tiên nghiệm mới.
:::

::: exercise exr:cp-gambler {level=2}
Một con bạc theo dõi một đồng xu cân đối. Đồng xu ra bốn mặt ngửa liên tiếp, và anh ta nói: “Năm mặt ngửa liên tiếp có xác suất $1/32$, nên lần tung tiếp theo ra mặt sấp với xác suất $31/32$.”

1. Trong mô hình của @sec:cp-coin-model, tìm xác suất để lần tung thứ năm ra mặt sấp, biết rằng bốn lần tung đầu ra mặt ngửa.
2. Tìm xác suất để ít nhất một trong năm lần tung đầu ra mặt sấp.
3. Hãy giải thích con bạc đã trả lời câu hỏi nào, và anh ta đã hỏi câu hỏi nào.
:::

::: exercise exr:cp-alternate {level=2}
Ann và Ben lần lượt gieo một con xúc xắc cân đối. Ann thắng nếu cô gieo được mặt 6, còn Ben thắng nếu anh gieo được mặt 5 hoặc mặt 6. Người thắng đầu tiên kết thúc trò chơi. Các lần gieo độc lập.

1. Ann gieo trước. Tìm xác suất để Ann thắng. Hãy dùng phương pháp của @ex:cp-taking-turns.
2. Ben gieo trước. Tìm xác suất để Ann thắng.
3. Chứng minh rằng trò chơi kết thúc với xác suất 1.
:::

::: exercise exr:cp-three-cards {level=2}
Một chiếc mũ có ba tấm thẻ. Một thẻ đỏ cả hai mặt, một thẻ trắng cả hai mặt, và một thẻ có một mặt đỏ và một mặt trắng. Bạn lấy ngẫu nhiên một thẻ và nhìn một mặt, được chọn ngẫu nhiên. Mặt đó màu đỏ. Tìm xác suất để mặt kia cũng màu đỏ. Nhiều người trả lời $1/2$. Hãy giải thích chỗ sai.
:::

::: exercise exr:cp-birthdays {level=2}
Có $n$ người trong một căn phòng. Ngày sinh của họ độc lập, và mỗi ngày sinh là một trong 365 ngày, mỗi ngày với xác suất $1/365$.

1. Dùng @prop:cp-multiplication-rule để chứng minh rằng xác suất để $n$ ngày sinh đôi một khác nhau là
$$\prod_{k=1}^{n-1} \left(1 - \frac{k}{365}\right).$$
2. Tìm $n$ nhỏ nhất sao cho xác suất có hai người trùng ngày sinh lớn hơn $1/2$.
3. Dùng $1 - x \le e^{-x}$ để chứng minh rằng tích ở phần 1 không vượt quá $e^{-n(n-1)/730}$.
:::

::: exercise exr:cp-bayes-lean {level=2 lean=true}
Trong Mathlib, `ProbabilityTheory.cond μ s` là độ đo $\mu$ lấy điều kiện theo tập $s$, và ký hiệu `μ[t | s]` là xác suất có điều kiện của $t$ khi biết $s$. Hãy chứng minh công thức Bayes ở dạng dưới đây. Định lý `ProbabilityTheory.cond_eq_inv_mul_cond_mul` làm phần việc chính; hãy đọc phát biểu của nó trước và xác định tập nào đóng vai trò nào.

```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) [IsFiniteMeasure μ]
    (A B : Set Ω) (hA : MeasurableSet A) (hB : MeasurableSet B) :
    μ[A | B] = (μ B)⁻¹ * μ[B | A] * μ A := by
  sorry
```

So sánh phát biểu này với @thm:bayes cho phân hoạch $A, A^c$. Phát biểu Lean không chứa phần nào của @thm:bayes?
:::

::: lean exr:cp-bayes-lean
:::

::: exercise exr:cp-secretary-sim {level=2 compute=true}
Một người quản lý phỏng vấn $n$ ứng viên cho một vị trí việc làm, theo một thứ tự ngẫu nhiên, trong đó cả $n!$ thứ tự đồng khả năng. Sau mỗi cuộc phỏng vấn, cô phải nhận hoặc loại ứng viên ngay lập tức, và cô chỉ thấy ứng viên đó xếp hạng thế nào so với những người đã phỏng vấn. Cô dùng quy tắc sau: loại $r$ ứng viên đầu tiên, rồi nhận ứng viên đầu tiên giỏi hơn mọi ứng viên trước đó.

1. Viết một chương trình mô phỏng quy tắc này với $n = 100$ và một giá trị $r$ cho trước, và ước lượng xác suất để cô nhận được ứng viên giỏi nhất. Dùng ít nhất $10^5$ thứ tự ngẫu nhiên.
2. Chạy chương trình với $r = 10, 20, \dots, 90$. Giá trị $r$ nào cho ước lượng cao nhất?
3. So sánh các ước lượng của bạn với công thức chính xác của @exr:cp-secretary.
:::

::: exercise exr:cp-blocks {level=3}
Cho $E_1, E_2, \dots$ là các biến cố độc lập toàn phần. Cho $I_1, I_2, \dots$ là các tập chỉ số hữu hạn, đôi một rời nhau, và đặt $F_k = \bigcap_{i \in I_k} E_i$.

1. Chứng minh rằng các biến cố $F_1, F_2, \dots$ độc lập toàn phần.
2. Dùng phần 1 để hoàn thành lập luận của @ex:cp-monkey. Lấy $E_i$ là biến cố “lần gõ thứ $i$ là chữ cái mà MATH cần ở vị trí của nó trong khối chứa nó”. Lần gõ thứ $i$ nằm ở vị trí $i - 4(k - 1)$ của khối $k$.
3. Chứng minh rằng phần 1 có thể sai khi hai trong các tập $I_k$ giao nhau.
:::

::: exercise exr:cp-runs {level=3}
Tung một đồng xu cân đối mãi mãi, như ở @sec:cp-coin-model.

1. Chứng minh rằng với xác suất 1, một loạt 10 mặt ngửa liên tiếp xảy ra vô hạn lần. Hãy dùng @exr:cp-blocks và bổ đề thứ hai của Borel và Cantelli.
2. Gọi $B_n$ là biến cố các lần tung từ $2^n + 1$ đến $2^n + n$ đều ra mặt ngửa. Chứng minh rằng với xác suất 1, chỉ có hữu hạn biến cố $B_n$ xảy ra.
3. Với $n \ge 2$, gọi $C_n$ là biến cố các lần tung từ $n^2 + 1$ đến $n^2 + \lfloor \log_2 n \rfloor$ đều ra mặt ngửa. Với xác suất 1, có vô hạn biến cố $C_n$ xảy ra không?
:::

::: exercise exr:cp-triple-product {level=3}
Tính độc lập toàn phần của $A, B, C$ đòi hỏi bốn quy tắc tích. Bài tập này cho thấy quy tắc cho cả ba biến cố không kéo theo các quy tắc cho từng cặp.

1. Cho $\Omega = \{1, 2, \dots, 8\}$ với xác suất đều. Tìm các biến cố $A, B, C$, mỗi biến cố có xác suất $1/2$, với $\mathbb{P}(A \cap B \cap C) = \mathbb{P}(A) \, \mathbb{P}(B) \, \mathbb{P}(C)$, nhưng $A$ và $B$ không độc lập.
2. Chứng minh rằng $n$ biến cố $A_1, \dots, A_n$ độc lập toàn phần khi và chỉ khi quy tắc tích đúng cho mọi họ $B_1, \dots, B_n$ trong đó mỗi $B_i$ là $A_i$ hoặc $A_i^c$.
:::

::: exercise exr:cp-conditional-independence {level=3}
Một túi có hai đồng xu. Đồng xu thứ nhất ra mặt ngửa với xác suất $p$, đồng xu thứ hai với xác suất $q$. Bạn lấy ngẫu nhiên một đồng xu và tung nó hai lần. Khi đã biết đồng xu, hai lần tung độc lập. Gọi $H_1$ và $H_2$ là các biến cố “lần tung thứ nhất ra mặt ngửa” và “lần tung thứ hai ra mặt ngửa”.

1. Tìm $\mathbb{P}(H_1)$, $\mathbb{P}(H_2)$ và $\mathbb{P}(H_1 \cap H_2)$.
2. Chứng minh rằng $\mathbb{P}(H_1 \cap H_2) \ge \mathbb{P}(H_1) \, \mathbb{P}(H_2)$, và dấu bằng chỉ xảy ra khi $p = q$.
3. Với $p = 1/2$ và $q = 9/10$, tìm $\mathbb{P}(H_2 \mid H_1)$. Hãy giải thích bằng lời vì sao một mặt ngửa ở lần tung thứ nhất làm cho mặt ngửa ở lần tung thứ hai dễ xảy ra hơn.
:::

::: exercise exr:cp-limsup-bounds {level=3}
Với một dãy biến cố $A_1, A_2, \dots$, giới hạn dưới là biến cố
$$\liminf_{n \to \infty} A_n = \bigcup_{n=1}^{\infty} \bigcap_{k=n}^{\infty} A_k.$$

1. Chứng minh rằng $\liminf A_n$ là biến cố “mọi biến cố $A_n$ đều xảy ra, trừ hữu hạn biến cố”, và phần bù của nó là $\limsup A_n^c$.
2. Chứng minh rằng
$$\mathbb{P}\Big(\liminf_{n \to \infty} A_n\Big) \le \liminf_{n \to \infty} \mathbb{P}(A_n) \le \limsup_{n \to \infty} \mathbb{P}(A_n) \le \mathbb{P}\Big(\limsup_{n \to \infty} A_n\Big).$$
3. Cho một ví dụ trong đó cả ba bất đẳng thức đều là bất đẳng thức ngặt.
:::

::: exercise exr:cp-secretary {level=4 source=ferguson1989}
Đây là bài toán thư ký của @exr:cp-secretary-sim, được giải chính xác. Đánh số các ứng viên $1, \dots, n$ theo thứ tự phỏng vấn, và gọi $r$ là số ứng viên mà người quản lý loại ngay từ đầu.

1. Với $1 \le r < n$, chứng minh rằng quy tắc nhận ứng viên giỏi nhất khi và chỉ khi ứng viên giỏi nhất là ứng viên $i$ với một $i > r$ nào đó, và người giỏi nhất trong các ứng viên $1, \dots, i - 1$ nằm trong $r$ người đầu tiên.
2. Suy ra rằng quy tắc thắng với xác suất
$$P_n(r) = \frac{r}{n} \sum_{i=r+1}^{n} \frac{1}{i - 1}.$$
3. Chứng minh rằng giá trị $r$ tốt nhất với $n = 4$ là $r = 1$, với $P_4(1) = 11/24$.
4. Cho $n \to \infty$ với $r/n \to x$, trong đó $0 < x < 1$. Chứng minh rằng $P_n(r) \to -x \ln x$. Tìm $x$ làm cho giới hạn này lớn nhất, và chứng minh rằng giá trị lớn nhất là $1/e$.
5. Chứng minh rằng không có quy tắc nào khác tốt hơn quy tắc tốt nhất có dạng này. Phần này khó hơn. Hãy chứng minh rằng một ứng viên ở vị trí $i$, giỏi nhất trong số những người đã phỏng vấn, là người giỏi nhất trong tất cả với xác suất $i/n$. Sau đó so sánh xác suất này với khả năng thắng nếu chờ tiếp.
:::

## Cùng trao đổi

- Một bác sĩ nói với bệnh nhân: “Xét nghiệm chính xác 95 phần trăm, nên bạn mắc bệnh với xác suất 95 phần trăm.” Hãy giải thích cho bệnh nhân, bằng các số đếm như ở @fig:cp-natural-frequencies, bác sĩ đã nhầm lẫn điều gì.
- Tính độc lập là một sự thật về thế giới hay là một tính chất của mô hình? Hãy thảo luận về hai biến cố trong đời sống hằng ngày mà người ta thường coi là độc lập, và cho biết chúng có thật sự độc lập không.
- Trong @sec:cp-two-children, đáp số phụ thuộc vào cách bạn biết được sự kiện. Hãy tìm một câu đố khác mà ở đó cách bạn nhận được thông tin làm thay đổi đáp số.
- Bổ đề thứ hai của Borel và Cantelli nói rằng một con khỉ sẽ gõ ra bất kỳ cuốn sách nào, với xác suất 1. Vì sao kết quả này không nói được điều gì hữu ích về những con khỉ thật hay những cuốn sách thật?
- Một tòa án được nghe rằng một người vô tội khớp mẫu ADN với xác suất một phần triệu. Tòa án còn cần con số nào khác, và vì sao?
