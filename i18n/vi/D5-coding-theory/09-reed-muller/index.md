---
title: "Mã Reed-Muller"
source: content/D5-coding-theory/09-reed-muller/index.md
source_hash: "9f0d3ee3"
translator: agent
reviewed_by: ""
---

Một tàu vũ trụ gần Sao Hỏa có máy phát yếu, và nhiều bit của nó đến nơi bị sai. Năm 1969 và 1971, ba tàu vũ trụ gửi mỗi lần 6 bit trong các từ 32 bit. Mã này sửa được mọi mẫu gồm 7 bit sai. Làm sao 64 từ có thể cách xa nhau đến thế, và làm sao tìm nhanh được từ gần nhất?

::: figure fig:rmc-opening {fig=d5-rmc-opening width=0.62}
Sáu mươi tư từ độ dài 32 của mã trên các tàu vũ trụ Mariner 6, 7 và 9, mỗi hàng một từ. Một ô được tô đậm là một chữ số 1. Ba mươi hai hàng đầu là các tổng của năm từ được đánh dấu ở bên trái, còn các hàng còn lại là phần bù của chúng.
:::

Câu trả lời lại là một danh sách giá trị (@fig:rmc-opening). Trong Chương 7, các đa thức có một biến, và trường phải lớn bằng độ dài. Bây giờ các đa thức có nhiều biến, và trường $\mathbb{F}_2$ là đủ.

## Mục tiêu

Sau chương này, bạn có thể:

- viết mọi hàm trên $\mathbb{F}_2^m$ thành một đa thức, và tìm nhanh các hệ số của nó;
- tìm số chiều, khoảng cách tối thiểu và mã đối ngẫu của một mã Reed-Muller;
- dựng một mã dài từ hai mã ngắn bằng các từ $(u, u + v)$;
- chặn số nghiệm của một đa thức nhiều biến;
- giải mã bằng bỏ phiếu theo đa số, và giải mã một mã bậc 1 bằng một phép biến đổi nhanh;
- đọc một bit của thông điệp từ hai chữ cái của một từ bị hỏng.

## Kiến thức cần có

Từ A4, bạn cần đa thức nhiều biến. Từ Chương 2, bạn cần mã đối ngẫu, và từ Chương 3, các mã Hamming, mã đơn hình và mã mở rộng. Từ Chương 4, bạn cần cận Plotkin (@thm:cbd-plotkin). Mục 9.4 dùng các mã Reed-Solomon của Chương 7.
