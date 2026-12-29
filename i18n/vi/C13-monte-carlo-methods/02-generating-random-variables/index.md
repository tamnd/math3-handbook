---
title: "Sinh các biến ngẫu nhiên"
source: content/C13-monte-carlo-methods/02-generating-random-variables/index.md
source_hash: "8e602256"
translator: agent
reviewed_by: ""
---

Một phương pháp Monte Carlo cần các mẫu từ một phân phối. Máy tính cho ta các từ 64 bit. Chương này biến các từ thành các số đều, biến các số đều thành các số có phân phối cho trước, rồi biến các số này thành các vectơ, các điểm trên mặt cầu, các hoán vị và các quá trình điểm. Với mỗi phương pháp, ta chứng minh rằng đầu ra có đúng phân phối nếu các từ đầu vào độc lập và đều, và ta đếm khối lượng công việc.

::: figure fig:rvgn-opening {fig=c13-rvgn-opening width=1.0 panels=2}
(a) Chuỗi các bước của @sec:rvgn-opening với hạt giống $2026$. Một từ $B_1$ trở thành biến đều $U$, rồi thành biến mũ $E$. Còn từ $B_2$ quyết định phép kiểm tra loại bỏ, và từ $B_3$ cho dấu của $Z$. (b) Biểu đồ tần suất của $10^5$ giá trị chuẩn từ ba phương pháp của chương này, mỗi phương pháp chạy từ SplitMix64 với hạt giống $2026$. Ba phương pháp đó là phép loại bỏ từ phân phối mũ, phương pháp Box-Muller, và phương pháp tỉ số các biến đều. Ba biểu đồ tần suất gần như trùng nhau. Đường cong là mật độ chuẩn.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tạo các số đều từ các từ, chặn sai số của chúng, và chứng minh rằng các điểm của một bộ sinh đồng dư tuyến tính nhân tính nằm trên ít hơn $(d! \, m)^{1/d}$ siêu phẳng;
- lấy mẫu bằng phương pháp nghịch đảo, với tìm kiếm tuần tự hoặc một bảng chỉ dẫn cho một phân phối rời rạc, và bằng phép loại bỏ với một hàm kẹp (squeeze), rồi đếm khối lượng công việc của mỗi cách;
- chứng minh rằng phương pháp tỉ số các biến đều và phương pháp ziggurat là chính xác, và tính tỉ lệ chấp nhận của chúng cho phân phối chuẩn;
- lấy mẫu các phân phối gamma bằng phương pháp của Marsaglia và Tsang, các vectơ Gauss bằng phân tích Cholesky, và các điểm đều trên một mặt cầu;
- lấy mẫu các hoán vị, các tập con của một luồng dữ liệu và các quá trình Poisson, và chứng minh rằng mỗi bộ lấy mẫu là chính xác;
- kiểm định một bộ sinh bằng các phép kiểm định khi bình phương, và nói những phép kiểm định như vậy có thể cho thấy điều gì và không thể cho thấy điều gì.

## Kiến thức cần có

Bạn cần Chương 13 của P1: [[pseudorandom-generator|các bộ sinh số giả ngẫu nhiên]] và RANDU (@def:pseudorandom-generator, @alg:randu), phép biến đổi ngược (@thm:inverse-transform), [[rejection-sampler|bộ lấy mẫu loại bỏ]] (@def:rejection-sampler, @thm:rejection-correct) và [[chi-squared-statistic|thống kê khi bình phương]] (@def:sim-chi-squared). Bạn cần [[exponential-distribution|phân phối mũ]], [[normal-distribution|phân phối chuẩn]] và [[gamma-distribution|phân phối gamma]] (@def:exponential-law, @def:normal-law, @def:gamma-law), và sai số chuẩn của một [[monte-carlo-estimator|ước lượng Monte Carlo]] (@thm:monte-carlo-error). Từ P3, bạn cần [[gaussian-random-vector|các vectơ Gauss]] (@def:lind-gaussian-vector, @prop:lind-gaussian-linear) và [[poisson-process|quá trình Poisson]] (@def:mkv-poisson-process, @thm:mkv-poisson-increments, @prop:mkv-order-statistics). Từ N6, bạn cần phép đổi biến (@thm:cvar-change-of-variables), định lý Tonelli (@thm:fub-tonelli) và [[image-measure|độ đo ảnh]] (@def:mfn-image). @sec:rvgn-gamma-vectors dùng [[cholesky-factorization|phân tích Cholesky]] (A1, @thm:cholesky).
