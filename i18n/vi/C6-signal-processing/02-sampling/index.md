---
title: "Định lý lấy mẫu"
source: content/C6-signal-processing/02-sampling/index.md
source_hash: "fb5e2a86"
translator: agent
reviewed_by: ""
---

Một máy ghi âm ghi lại 8000 số mỗi giây. Bạn phát cho nó một âm thuần 7000 Hz, và khi nó phát lại các số đó, bạn nghe thấy 1000 Hz. Khi âm phát ra cao dần lên, âm nghe được lúc lên lúc xuống (@fig:smpl-folding). Vậy làm sao một danh sách số có thể chứa được một âm thanh?

::: figure fig:smpl-folding {fig=c6-smpl-folding width=0.95}
Tần số nghe được theo tần số phát ra, với $8000$ mẫu mỗi giây. Một âm $7$ kHz được nghe thành $1$ kHz.
:::

N8 đã chứng minh rằng ta tìm lại được một hàm không có tần số cao từ các mẫu của nó. Chương này hỏi định lý ấy còn lại những gì trong thực hành. Tín hiệu thật có các tần số cao. Mẫu thật thì bị làm tròn, vài mẫu bị mất, và vài mẫu đến vào những thời điểm không đều.

Một bộ lọc đặt trước phép lấy mẫu là lựa chọn tốt nhất theo nghĩa bình phương tối thiểu. Một tốc độ cao hơn làm cho các mẫu phụ thuộc lẫn nhau, nhờ đó tìm lại được một mẫu bị mất. Nhiễu cộng vào trước khi làm tròn rồi trừ đi sau đó làm cho sai số độc lập với tín hiệu. Và nếu có bộ nhớ thì một bit cho mỗi mẫu là đủ.

Các chương trình nằm trong `examples/C6/sampling/`.

## Mục tiêu

Sau chương này, bạn có thể:

- tính tần số, dấu và chiều mà ta nhận thấy ở một âm sau khi lấy mẫu;
- mô tả phổ của các mẫu dưới dạng một tổng các bản sao;
- giải thích bằng một phép chiếu trực giao vì sao bộ lọc phải đứng trước phép lấy mẫu;
- chọn một nhân giảm nhanh ở một tốc độ cao hơn, và tính các mẫu bị mất từ một hệ tuyến tính;
- tìm độ suy giảm của một khâu giữ theo đêxiben, và số bit cần cho một tỉ số tín hiệu trên nhiễu cho trước;
- dùng nhiễu rung để làm cho sai số làm tròn độc lập với tín hiệu;
- chạy một bộ chuyển đổi một bit và chặn sai số của nó;
- lấy mẫu một dải tần ở tốc độ thấp, dùng các mẫu không đều, và đổi một tốc độ theo một phân số.

## Kiến thức cần có

Từ N8 bạn cần biến đổi Fourier trên đường thẳng và trên $L^2(\mathbb{R})$ (@prop:ftr-rules, @def:plch-transform-l2, @thm:plch-plancherel), và Mục 7.6 về các hàm có băng tần giới hạn (@def:psum-band-limited, @thm:psum-sampling, @cor:psum-aliasing). Mục 2.8 dùng bất đẳng thức Wirtinger (@prop:fwrk-wirtinger-interval). Từ N7 bạn cần hệ trực chuẩn đầy đủ (@def:hilb-complete-system). Mục 2.6 dùng phương sai và các biến ngẫu nhiên độc lập (@def:variance, @def:independent-random-variables). Từ Chương 1 bạn cần tín hiệu, biến đổi của tín hiệu và tích chập (@def:ltis-signal, @def:ltis-frequency-response, @def:ltis-convolution).
