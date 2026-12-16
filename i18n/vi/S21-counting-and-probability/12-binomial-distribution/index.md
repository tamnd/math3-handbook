---
title: "Phân phối nhị thức"
source: content/S21-counting-and-probability/12-binomial-distribution/index.md
source_hash: "6cf609e4"
translator: agent
reviewed_by: ""
---

Một cầu thủ bóng rổ ném phạt trúng 70% số lần. Trong một trận đấu, cô ném phạt 10 lần. Số lần ném trúng có khả năng nhất là 7, bằng 70% của 10. Nhưng khả năng ném trúng đúng 7 lần là bao nhiêu? Nhiều người đoán một số lớn hơn một nửa. Đáp số thật là khoảng 0.27. Trong gần ba trận trên bốn trận, cô ném trúng một số lần khác.

::: figure fig:bdi-opening {fig=s21-bdi-opening width=0.85}
Xác suất ném trúng $k$ lần trong 10 lần ném phạt, khi mỗi lần ném trúng với xác suất 0.7, với $k = 0$ đến 10. Cột cao nhất, tại $k = 7$, là khoảng 0.27. Số lần ném trúng trung bình là 7.
:::

@fig:bdi-opening cho thấy xác suất của mỗi số lần ném trúng. Mỗi lần ném là một phép thử có hai kết quả, trúng hoặc trượt. Các lần ném lặp lại với cùng khả năng, và một lần ném không thay đổi lần ném tiếp theo. Số lần thành công trong các phép thử như vậy có một phân phối có công thức. Đó là phân phối nhị thức, và công thức của nó dùng các hệ số nhị thức của Chương 3 và định lý nhị thức của Chương 5. Chương này tìm công thức đó, nghiên cứu hình dạng biểu đồ cột của nó, và tìm trung bình và phương sai của nó bằng các công cụ của Chương 11. Mục cuối cùng dùng nó cho một phép kiểm định đầu tiên: một đồng xu có cân đối không?

::: note {for=teachers}
@sec:bdi-trials định nghĩa một phép thử Bernoulli và các phép thử độc lập lặp lại, và tìm xác suất của một dãy kết quả. @sec:bdi-formula đếm các dãy có $k$ lần thành công và chứng minh rằng các xác suất có tổng bằng 1 bằng @thm:bnt-binomial. @sec:bdi-shape tìm số lần thành công có khả năng nhất từ tỉ số của hai số hạng liền nhau. @sec:bdi-mean có được trung bình $np$ và phương sai $np(1 - p)$ từ các biến chỉ thị, gần như không cần tính toán. @sec:bdi-decide là một cái nhìn đầu tiên ngắn gọn về một phép kiểm định thống kê; nó chỉ dùng các từ của cuốn sách này và để lại ngôn ngữ hình thức cho S22. Học sinh thường nghĩ rằng giá trị có khả năng nhất là có khả năng cao. Hãy dùng @fig:bdi-opening và @fig:bdi-grow để chỉ ra rằng không phải vậy.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. quyết định xem một phép thử có phải là một dãy các phép thử Bernoulli hay không, và tìm xác suất của một dãy kết quả;
2. dùng công thức $P(X = k) = \binom{n}{k} p^k (1 - p)^{n-k}$, và chứng minh bằng định lý nhị thức rằng các xác suất này có tổng bằng 1;
3. tìm số lần thành công có khả năng nhất, và mô tả hình dạng của biểu đồ cột;
4. dùng $E(X) = np$ và $\operatorname{Var}(X) = np(1 - p)$, và chứng minh chúng bằng các biến chỉ thị;
5. tính xác suất của một kết quả cách trung bình ít nhất xa bằng một kết quả quan sát được, và dùng nó để đánh giá một đồng xu có cân đối không.

## Những gì bạn cần

Từ Chương 3, bạn cần các [[binomial-coefficient-school|hệ số nhị thức]] $\binom{n}{k}$ của @def:cmb-combination, và từ Chương 5, [[binomial-theorem-school|định lý nhị thức]] @thm:bnt-binomial và @prop:bnt-rise. Từ Chương 9, bạn cần các [[independent-trials|phép thử độc lập]]. Từ Chương 11, bạn cần các [[random-variable-school|biến ngẫu nhiên]], các [[indicator-of-event|biến chỉ thị]], [[linearity-of-expectation|tính tuyến tính của kỳ vọng]] @thm:rvr-linearity và [[variance-school|phương sai]].
