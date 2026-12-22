---
title: "Mã, khoảng cách và kênh có nhiễu"
source: content/D5-coding-theory/01-codes-channel/index.md
source_hash: "339b690d"
translator: agent
reviewed_by: ""
---

Bạn muốn gửi 4 bit qua một đường dây đôi khi lật một bit, và bên nhận phải khôi phục được chúng ngay cả khi một bit đến nơi bị sai. Gửi mỗi bit ba lần tốn 12 bit. Mã Hamming của A1 làm cùng công việc đó với 7 bit (@fig:chan-opening).

::: figure fig:chan-opening {fig=d5-chan-opening width=1}
Mã Hamming của A1 (@alg:hamming), đặt 4 bit dữ liệu vào 7 bit, mã hóa từ dữ liệu 1011 thành từ mã 0110011. Đường dây lật bit 5, nên bên nhận được 0110111. Hội chứng của từ nhận được là 101, tức là 5 trong hệ cơ số hai, nên bên nhận lật lại bit 5 và đọc dữ liệu ở các vị trí 3, 5, 6 và 7. Đây là lần chạy của @ex:hamming-run.
:::

Có thể làm việc đó với 6 bit không? Một phép tìm kiếm bằng máy tính nói là không, và @sec:chan-codes cho lý do: mã cần khoảng trống quanh mỗi từ mã, và độ dài 6 không có đủ. Chương này làm cho các chữ "khoảng trống" và "quanh" trở nên chính xác bằng khoảng cách Hamming, rồi đưa thêm xác suất vào. Khi mỗi bit bị lật với xác suất $p$, phải dành bao nhiêu phần của mỗi từ cho việc kiểm tra? Định lý Shannon trả lời: đạt được mọi tốc độ nhỏ hơn $1 - h(p)$ với xác suất thất bại nhỏ tùy ý, trong đó $h$ là hàm entropy nhị phân.

## Mục tiêu

Sau chương này, bạn có thể:

- tính khoảng cách, trọng số, khoảng cách tối thiểu và thể tích của một quả cầu Hamming;
- nói một mã có khoảng cách tối thiểu $d$ phát hiện và sửa được bao nhiêu lỗi và bao nhiêu ký hiệu bị xóa;
- mô hình hóa kênh nhị phân đối xứng và kênh xóa nhị phân bằng các không gian tích, và tính xem một mã thất bại thường xuyên đến mức nào;
- chứng minh rằng giải mã hợp lý cực đại chính là giải mã theo từ mã gần nhất trên kênh nhị phân đối xứng;
- chặn thể tích của một quả cầu Hamming bằng hàm entropy $q$-phân;
- chứng minh định lý Shannon cho kênh nhị phân đối xứng bằng các mã ngẫu nhiên;
- chạy các chương trình trong `examples/D5/channel` và so sánh chúng với các công thức.

## Kiến thức cần có

Từ D1, bạn cần [[word|từ]] trên một bảng chữ cái (@def:word), [[hypercube-graph|siêu lập phương]] và [[graph-distance|khoảng cách]] trong một đồ thị, và [[finite-probability-space|không gian xác suất hữu hạn]] cùng các tích của chúng (@def:dp-product-space). Bạn cũng cần luật nhị thức (@prop:dp-binomial), [[expectation-finite|kỳ vọng]] và tính tuyến tính của nó (@thm:linearity-expectation-finite), và các bất đẳng thức Markov (@prop:dp-markov) và Chebyshev (@thm:chebyshev-finite). Từ F1, bạn cần [[binomial-coefficient|hệ số nhị thức]] và định lý nhị thức. Từ N1, bạn cần giới hạn, tính liên tục và dấu của đạo hàm, và từ S18 các quy tắc tính lôgarit. Từ A1, bạn cần trường $\mathbb{F}_2$ và mã Hamming của Mục 4.7 (@eq:hamming-matrix, @alg:hamming).
