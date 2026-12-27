---
title: "Kênh đa truy nhập và kênh quảng bá"
source: content/P5-information-theory/12-multiuser-channels/index.md
source_hash: "3a90ea26"
translator: agent
reviewed_by: ""
---

Hai người nói chuyện với bạn cùng một lúc. Bạn có hiểu được cả hai không? Hai người nghe bạn nói, một người ở gần và một người ở xa. Bạn có thể nói với mỗi người một điều riêng không? Cho đến nay, một kênh có một bên gửi và một bên nhận. Chương này thêm một bên thứ ba.

Ví dụ nhỏ nhất gồm hai bit được cộng với nhau, như trong @fig:mbch-adder.

::: figure fig:mbch-adder {fig=p5-mbch-adder width=1.0}
Hai bên gửi và một bên nhận. Mỗi bên gửi đưa vào một bit, và bên nhận thấy tổng của hai bit. Với các bit cân đối, các tổng 0, 1 và 2 có các xác suất $\frac14$, $\frac12$ và $\frac14$. Chỉ khi tổng bằng 1 thì bên nhận mới không biết hai bit đó.
:::

Một con số không còn đủ để mô tả những gì có thể làm được. Nếu một bên gửi nói nhanh hơn thì bên kia có thể phải nói chậm lại. Câu trả lời là một tập các cặp tốc độ, tức là một miền trong mặt phẳng. Với hai bên gửi, ta tìm được miền này cho mỗi kênh không nhớ. Với hai bên nhận, ta tìm được miền này nếu một bên nghe thấy một bản sao có nhiễu của những gì bên kia nghe thấy.

Các công cụ là những công cụ của các Chương 7 đến 10: mã ngẫu nhiên, các từ điển hình và bất đẳng thức Fano. Những điều mới là ba phép đếm sai số thay cho một, các từ mã xếp thành các đám mây, và một bổ đề về entropy của các bit có nhiễu.

## Mục tiêu

Sau chương này bạn có thể:

- tính ba cận cho một kênh có hai bên gửi, và vẽ ngũ giác của kênh đó;
- chứng minh định lý mã hóa và phần đảo cho hai bên gửi;
- tìm miền của hai bên gửi với nhiễu chuẩn, và giải mã lần lượt từng bên;
- nhận biết một kênh quảng bá có suy giảm hay không;
- xây dựng một mã chồng chất, và tính hai tốc độ của mã đó;
- chứng minh bổ đề bà Gerber và dùng bổ đề này cho hai kênh nhị phân đối xứng;
- nói được những miền nào với ba bên là chưa biết.

## Kiến thức cần có

Chương 1: @lem:entr-gibbs, @thm:entr-chain-rule, @thm:entr-conditioning. Chương 2: @ex:mutu-two-bits, @eq:mutu-star, @eq:mutu-conditional-forms, @eq:mutu-independent-condition, @thm:mutu-chain-rule, @prop:mutu-continuous, @thm:mutu-data-processing. Chương 7: @prop:cpty-examples. Chương 8: @thm:cnvs-fano, @thm:cnvs-feedback. Chương 9: @def:ccth-jointly-typical, @thm:ccth-joint-aep, @rem:ccth-many. Chương 10: @sec:gchn-channel, @lem:gchn-levels, @lem:gchn-output, @thm:gchn-coding, @lem:gchn-product-bound, @eq:gchn-sign-sum, @eq:gchn-normal-divergence, @eq:gchn-epi, @exr:gchn-time-slots. P1: @thm:union-bound, @thm:markov-inequality, @thm:chebyshev-inequality, @thm:clt-mgf. N1: @thm:intermediate-value, @prop:convex-second-derivative, @prop:jensen-finite. N3: @thm:cpt-heine-borel, @thm:mcont-compact-image.

Hàm $\log$ có cơ số 2, và $\ln$ là lôgarit tự nhiên. Với một số $p$ trong $[0, 1]$, ta viết $h(p)$ cho entropy nhị phân, và với một biến ngẫu nhiên $X$ có mật độ, $h(X)$ là entropy vi phân của biến đó. Với hai số, ta đặt $a * b = a (1 - b) + (1 - a) b$, như trong @eq:mutu-star. Hàm $C(t) = \frac12 \log(1 + t)$ xuất hiện trong @sec:mbch-gaussian-mac và @sec:mbch-open. Các chữ cái $P$ và $N$ ở hai mục đó là các công suất. Chữ hoa $U$ là một chữ cái giúp xây dựng mã và không được gửi đi. Chữ thường $u^n$ hoặc $x^n$ là một từ gồm $n$ chữ cái.

Các chương trình nằm trong `examples/P5/networks/`.
