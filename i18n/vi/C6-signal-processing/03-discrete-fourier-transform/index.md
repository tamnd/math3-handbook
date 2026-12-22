---
title: "Biến đổi Fourier rời rạc và FFT"
source: content/C6-signal-processing/03-discrete-fourier-transform/index.md
source_hash: "9b3d0bff"
translator: agent
reviewed_by: ""
---

Bạn ghi một âm thanh trong một phần tám giây, được 1024 số ở tốc độ 8000 mẫu mỗi giây, và bạn muốn biết trong đó có những nốt nào. Máy tính nhận 1024 số ấy và trả về 1024 số phức trong thời gian ngắn hơn một miligiây rất nhiều. @fig:fftp-bins cho thấy những số lớn nhất trong đó, với bản ghi của một âm thuần 440 Hz. Không có phần tử nào ứng với 440 Hz. Hai phần tử ở gần đó thì lớn, và nhiều phần tử khác không bằng không. Các số này nói gì về âm thanh?

::: figure fig:fftp-bins {fig=c6-fftp-bins width=1}
Một âm 440 Hz có biên độ 1, được cắt còn 1024 mẫu ở tốc độ 8000 mẫu mỗi giây. Đường cong mảnh là $\frac{2}{N} \lvert \hat x \rvert$, độ lớn của biến đổi của tín hiệu cắt, tính theo đơn vị của biên độ. Các chấm là giá trị của nó tại các ngăn, cách nhau $7.8125$ Hz. Âm nằm ở vị trí $56.32$ (đường nét đứt). Ngăn 56 cho $0.840$ và ngăn 57 cho $0.395$.
:::

Hai mục đầu tập đọc một phổ như vậy. Vì sao một âm lại trải ra trên nhiều phần tử, và một cửa sổ làm cách nào để ta thấy được một âm yếu bên cạnh một âm mạnh? Các mục tiếp theo nói về tốc độ. Biến đổi nhanh của N8 cần độ dài là một lũy thừa của 2. Ta bỏ điều kiện này, lọc những tín hiệu quá dài đối với một phép biến đổi, giải các hệ tuyến tính, và chặn các sai số làm tròn.

Mục cuối nói về nhiễu. Phổ của nhiễu vẫn gồ ghề dù ta ghi lâu đến đâu. Ta tìm phân phối của các phần tử của nó, và từ đó có một phép kiểm định phân biệt một âm ẩn trong nhiễu với sự ngẫu nhiên.

Các chương trình nằm trong `examples/C6/fft/`.

## Mục tiêu

Sau chương này, bạn có thể:

- đọc các tần số và biên độ từ một biến đổi Fourier rời rạc, và chọn một cửa sổ cho một phép đo;
- tính các biến đổi có độ dài bất kỳ với chi phí cỡ $N \log N$, kể cả khi $N$ nguyên tố, và đếm các phép toán;
- lọc một tín hiệu dài theo từng khối, và chọn độ dài của các khối;
- giải một hệ Toeplitz bằng phương pháp gradient liên hợp với một tiền điều kiện tuần hoàn;
- chặn sai số làm tròn của biến đổi nhanh;
- lấy trung bình các chu kỳ đồ, và kiểm định xem một đỉnh trong phổ là một âm hay là nhiễu.

## Kiến thức cần có

Bạn cần biến đổi Fourier rời rạc (@def:cip-dft), biến đổi cơ số 2 (@thm:fagr-fft, @thm:tgi-fft-count), và định lý tích chập cùng với phép đệm số không (@thm:tgi-convolution, @prop:tgi-zero-padding). Từ tập này, bạn cần biến đổi $\hat x(\omega)$ của một tín hiệu (@def:ltis-frequency-response), nhiễu trắng (@def:ltis-white-noise) và sự gập tần số (@prop:smpl-folding). Mục 3.6 dùng phương pháp gradient liên hợp có tiền điều kiện (@alg:pcd-pcg, @prop:cgm-cluster), và Mục 3.7 dùng mô hình của các sai số làm tròn (@lem:bks-gamma-rules). Mục 3.8 dùng phân phối chuẩn, phân phối mũ và phân phối khi bình phương (@def:normal-law, @def:exponential-law, @def:cl-chi-squared).
