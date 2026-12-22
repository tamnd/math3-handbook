---
title: Lý thuyết đổi mới
source: content/P4-stochastic-processes/07-renewal-theory/index.md
source_hash: "9a003a13"
translator: agent
reviewed_by: ""
---

Một chiếc đèn sáng cả ngày lẫn đêm, và mỗi bóng đèn được thay ngay khi nó hỏng. Trung bình một bóng đèn sống được 2 nghìn giờ. @fig:renw-opening cho thấy một chiếc đèn mô phỏng. Bóng đèn mà bạn gặp vào một ngày ở xa thời điểm bắt đầu lại sống lâu hơn thế. Tính trung bình, nó sống $\mathbb{E}[X^2] / \mathbb{E}[X]$ nghìn giờ với tuổi thọ $X$, nếu $X$ có hàm mật độ và mômen bậc hai hữu hạn.

::: figure fig:renw-opening {fig=p4-renw-opening width=1.0}
Một chiếc đèn mô phỏng cho đến thời điểm $20$. Mỗi thanh là đời sống của một bóng đèn, và các thanh đổi sắc độ tại mỗi lần hỏng. Đường nét đứt nhìn vào chiếc đèn tại thời điểm $14$. Bóng đèn gặp ở đó có đời sống $5.67$, dài hơn nhiều so với trung bình.
:::

Chương này nghiên cứu các sự kiện lặp lại sau những khoảng cách độc lập cùng phân phối, với phân phối bất kỳ. Các lần thăm một trạng thái của một xích Markov và các thời điểm một hàng đợi trở nên trống là những ví dụ khác. Phương pháp ở đây cắt một quỹ đạo ngẫu nhiên thành các chu kỳ độc lập cùng phân phối, rồi đọc ra dáng điệu về lâu dài từ một chu kỳ.

Nửa đầu của chương tìm số trung bình các sự kiện, trong $[0, t]$ và trong một cửa sổ ở xa, và cùng với đó là tuổi của bóng đèn. Nửa sau dùng các chu kỳ. Chúng cho chi phí trên một đơn vị thời gian, số khách hàng trung bình trong một hàng đợi, và định lý giới hạn trung tâm cho xích Markov. Ở cuối chương, định lý này dự đoán số ngày mưa trong một mùa đông ở Los Angeles thay đổi bao nhiêu từ năm này sang năm khác. Bản ghi dao động nhiều hơn thế.

Các ví dụ Go nêu một hạt giống $s$ cho bộ sinh `rand.New(rand.NewPCG(s, 2026))` của Go. Các chương trình vẽ hình dùng bộ sinh của numpy.

## Mục tiêu

Sau chương này, bạn có thể:

- tính hàm đổi mới của một phân phối, bằng một công thức, bằng một phương trình đổi mới trên một lưới, hoặc bằng đường tiệm cận của nó;
- viết một giá trị trung bình thành nghiệm của một phương trình đổi mới và tìm giới hạn của nó bằng định lý đổi mới then chốt;
- tìm các phân phối giới hạn của tuổi và của thời gian còn lại, và giải thích nghịch lý kiểm tra;
- tính một chi phí về lâu dài hoặc một tỉ lệ thời gian từ một chu kỳ;
- dùng định luật Little, và tính độ dài trung bình của một hàng đợi M/G/1;
- cho phương sai trong định lý giới hạn trung tâm cho một xích Markov.

## Kiến thức cần có

Từ P3 bạn cần luật mạnh số lớn và dạng của nó cho số lần đổi mới (Chương 4), cùng [[stopping-time|thời điểm dừng]] và đẳng thức Wald (Chương 10). Bạn cũng cần định lý Slutsky (Chương 5) và quá trình Poisson (Chương 12) của P3. Từ Chương 2 của cuốn sách này bạn cần các chuyến đi của một xích, tính hồi quy dương và định lý hội tụ. Từ Chương 3 bạn cần tiêu chuẩn Foster cho một chứng minh. Từ P1 bạn cần phân phối gamma và định lý giới hạn trung tâm.
