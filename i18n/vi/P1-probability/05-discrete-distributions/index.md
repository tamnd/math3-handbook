---
title: Các phân phối rời rạc kinh điển
source: content/P1-probability/05-discrete-distributions/index.md
source_hash: "1fbc799f"
translator: agent
reviewed_by: ""
---

Từ năm 1875 đến năm 1894, quân đội Phổ ghi lại, cho mỗi quân đoàn và mỗi năm, số binh sĩ chết vì bị ngựa đá. Cái chết như vậy rất hiếm, và không ai đoán trước được. Thế nhưng các số đếm vẫn tuân theo một quy luật. Năm 1898, Ladislaus von Bortkiewicz lấy 200 quân đoàn-năm như thế và đếm xem bao nhiêu quân đoàn-năm không có ai chết, có một người chết, hai người chết, và cứ thế [@bortkiewicz1898]. @fig:dl-rare-events so sánh các số đếm của ông với dự đoán của một công thức, $200 \, e^{-\lambda} \lambda^k / k!$ với $\lambda = 0.61$. Hai nhóm cột gần như bằng nhau.

::: figure fig:dl-rare-events {fig=p1-rare-events width=1}
Số liệu ngựa đá. (a) Số quân đoàn-năm có 0, 1, 2, 3 và 4 người chết (cột), và số mà phân phối Poisson với kỳ vọng 0.61 dự đoán (chấm). (b) Cùng phép so sánh đó, tính theo tỉ lệ trên 200 quân đoàn-năm, với một thang đo làm các ô nhỏ hiện rõ.
:::

Công thức đó là phân phối Poisson, và chương này giải thích vì sao nó khớp. Mỗi binh sĩ có một khả năng nhỏ bị chết trong một năm, và có rất nhiều binh sĩ. Số biến cố hiếm trong nhiều cơ hội độc lập thì gần với phân phối Poisson, bất kể chi tiết của các xác suất đó ra sao. Cũng phân phối đó đếm số lỗi đánh máy trên một trang, số cuộc gọi tới một tổng đài hỗ trợ trong một phút và số nguyên tử phân rã trong một giây.

Phân phối Poisson là một trong sáu phân phối rời rạc kinh điển. Tất cả đều đến từ một mô hình đơn giản: một dãy phép thử, mỗi phép thử thành công hoặc thất bại. Phân phối Bernoulli mô tả một phép thử. Phân phối nhị thức đếm số lần thành công trong $n$ phép thử độc lập. Phân phối hình học và phân phối nhị thức âm đếm số phép thử cho đến lần thành công đầu tiên hoặc lần thành công thứ $r$. Phân phối siêu bội đếm số lần thành công khi ta lấy không hoàn lại từ một cái bình. Phân phối Poisson là giới hạn của phân phối nhị thức khi số phép thử rất lớn và thành công rất hiếm. Chương 3 đã gặp bốn phân phối trong số này dưới dạng ví dụ (@ex:rv-pmf-examples). Ở đây, mỗi phân phối được cho kỳ vọng, phương sai, hình dạng và các tình huống mà nó mô tả. Cuối chương, một bảng tập hợp tất cả lại.

## Mục tiêu

Học xong chương này, bạn có thể:

- nhận ra phân phối Bernoulli, nhị thức, hình học, nhị thức âm, siêu bội và Poisson trong mô tả của một phép thử ngẫu nhiên;
- tính xác suất, kỳ vọng và phương sai của từng phân phối, và chứng minh các công thức của kỳ vọng và phương sai;
- chứng minh tính không nhớ của phân phối hình học, và giải thích ý nghĩa của nó đối với một thời gian chờ;
- quyết định khi nào phân phối siêu bội gần với phân phối nhị thức, và chứng minh giới hạn đó;
- chứng minh rằng các phân phối nhị thức với $np \to \lambda$ tiến tới phân phối Poisson với kỳ vọng $\lambda$, và dùng phân phối Poisson cho các biến cố hiếm;
- khớp một phân phối Poisson với các số đếm như số liệu ngựa đá, và đánh giá độ khớp.

## Kiến thức cần có

Từ Chương 2, bạn cần các biến cố độc lập và mô hình tung đồng xu vô hạn lần (@def:mutually-independent, @thm:cp-coin-tossing). Từ Chương 3, bạn cần các biến ngẫu nhiên rời rạc và hàm khối xác suất của chúng (@def:rv-discrete, @def:pmf). Từ Chương 4, bạn cần kỳ vọng, tính tuyến tính, phương sai và công thức đuôi (@def:expectation-discrete, @thm:linearity-expectation, @prop:variance-formula, @prop:tail-formula). Từ giáo trình giải tích, bạn cần chuỗi hình học (@eq:ser-geometric), phép lấy đạo hàm chuỗi lũy thừa (@thm:power-series-differentiable), chuỗi nhị thức (@thm:binomial-series) và giới hạn $(1 + x/n)^n \to e^x$ (@prop:elem-exp-limit).
