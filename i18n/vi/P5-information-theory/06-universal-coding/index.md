---
title: "Mã hóa phổ dụng và các thuật toán Lempel-Ziv"
source: content/P5-information-theory/06-universal-coding/index.md
source_hash: "59c51928"
translator: agent
reviewed_by: ""
---

Một chương trình nén tệp nhận một tệp từ một người lạ. Chương trình không biết ai đã viết tệp này, viết bằng ngôn ngữ nào, và các chữ cái nối tiếp nhau với những xác suất nào. Các mã của Chương 5 cần các xác suất này. Vậy mà những chương trình như thế vẫn làm việc tốt. Làm sao một mã có thể tốt cho một nguồn mà không ai mô tả cho nó?

Câu trả lời là chính văn bản mô tả nguồn của mình. @fig:lziv-opening cho thấy một bộ mã hóa phỏng đoán bit tiếp theo từ các bit mà nó đã thấy. Bên đọc cũng đã thấy đúng các bit đó, nên đưa ra cùng một phỏng đoán, và không cần gửi bảng xác suất nào. Sau 60 bit, giá trị phỏng đoán là 0.24, không xa xác suất đúng 0.3.

::: figure fig:lziv-opening {fig=p5-lziv-opening width=1.0}
Phỏng đoán của một mã biết học dọc theo 60 lần tung một đồng xu có xác suất 0.3 cho số 1. Các chấm ở phía trên và ở phía dưới là các lần tung ra 1 và ra 0. Đường nét liền cho biết xác suất phỏng đoán của số 1 trước mỗi lần tung, và đường nét đứt là xác suất đúng. Cả văn bản tốn 50.3 bit, còn một mã biết đồng xu cần 48.0 bit.
:::

Chương này có hai phần. Phần thứ nhất xét một lớp nguồn với một vài số chưa biết, chẳng hạn tất cả các đồng xu. Ở phần này ta tìm được cái giá chính xác của việc không biết: khoảng $\frac12 \log n$ bit cho mỗi số chưa biết, trong một văn bản gồm $n$ chữ cái. Ta đưa ra một mã không phải trả nhiều hơn thế, và ta chứng minh rằng không mã nào trả ít hơn.

Phần thứ hai hoàn toàn không dùng lớp nguồn nào được mô tả bằng các số. Phương pháp của Lempel và Ziv cắt văn bản thành các mẩu mà nó đã thấy trước đó, và gửi các con trỏ chỉ tới các mẩu ấy. Ta chứng minh rằng chi phí của phương pháp này cho mỗi chữ cái dần tới tốc độ entropy với mỗi nguồn ergodic, dù nguồn nhớ xa đến đâu.

## Mục tiêu

Sau chương này bạn có thể:

- chuyển một mã thành một phân phối và một phân phối thành một mã, và tính độ dư thừa và độ hối tiếc;
- mã hóa các bit bằng ước lượng Krichevsky-Trofimov, và chứng minh rằng độ hối tiếc của ước lượng này không vượt quá $\frac12 \log n + 1$;
- chứng minh rằng không mã nào có cái giá nhỏ hơn $\frac12 \log n - 2$ cho tất cả các đồng xu;
- tách một văn bản thành các cụm của Lempel và Ziv, và viết một bộ mã hóa và một bộ giải mã;
- chứng minh rằng mã Lempel-Ziv đạt tới tốc độ entropy của mỗi nguồn ergodic;
- tìm thời gian quay lại trung bình của một chữ cái hoặc một từ, và dùng thời gian này cho một mã có các con trỏ chỉ về quá khứ.

## Kiến thức cần có

Chương 1: @lem:entr-gibbs, @thm:entr-bounds và @thm:entr-chain-rule. Chương 2: @def:mutu-divergence và @thm:mutu-nonnegative. Chương 4: @def:aepr-stationary, @thm:aepr-rate-exists, @thm:aepr-markov-aep và @def:aepr-ergodic. Chương 5: @thm:srcd-entropy-bound, @thm:srcd-competitive và @thm:srcd-arithmetic. P1: @thm:jensen, @thm:markov-inequality, @prop:cl-beta-function, @thm:normal-density-integrates và @thm:continuity-of-probability.

Như trước đây, $\log$ là lôgarit cơ số 2. Từ $x^n$ là $x_1 x_2 \ldots x_n$, và $h(t)$ là entropy của một đồng xu có xác suất $t$. Ta quy ước $0^0$ bằng 1.

Các chương trình nằm trong `examples/P5/universal/`.
