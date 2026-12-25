---
title: "Ghi chú"
source: content/T8-diophantine-approximation/05-gelfond-schneider/notes.md
source_hash: "1e6d65cf"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hilbert đặt câu hỏi này vào năm 1900 [@hilbert1902b]. Năm 1929, Gelfond chứng minh rằng $\alpha^\beta$ siêu việt nếu $\beta$ là một số vô tỉ trong một trường bậc hai ảo, và kết quả này bao gồm $e^\pi$ [@gelfond1929]. Năm 1930, Kuzmin xử lý các số $\beta$ bậc hai thực, và kết quả này bao gồm $2^{\sqrt2}$ [@kuzmin1930]. Năm 1934, Gelfond [@gelfond1934] và Schneider [@schneider1935] chứng minh định lý tổng quát, độc lập với nhau và với các hàm khác nhau. @sec:dgsc-real theo cách chọn hàm của Schneider, và @sec:dgsc-gelfond theo cách chọn của Gelfond.

Siegel phát biểu bổ đề của mình vào năm 1929 cho các hàm khác [@siegel1929]. Laurent thay hàm phụ trợ bằng một định thức [@laurent1994].

## Đi tiếp từ đây

Chương 6 xét các dạng tuyến tính của nhiều hơn hai lôgarit. Ở đó, một cận dưới thay cho “khác không”, như trong @exr:dgsc-lower-bound. Chương 7 chứng minh dạng chặt của bổ đề Siegel. T22 chứng minh định lý Schneider-Lang, trong đó có định lý của chương này.

Trong Mathlib [@mathlib2026], bổ đề Siegel là `Int.Matrix.exists_ne_zero_int_vec_norm_le` trong tệp `NumberTheory/SiegelsLemma.lean`. Một phiên bản cho các trường số nằm trong tệp `NumberTheory/NumberField/House.lean`. Phiên bản mà quyển sách này dùng không có định lý Gelfond-Schneider.

## Sách khác

Chương 2 của [@baker1975b] nói về các dạng tuyến tính của các lôgarit và chứa định lý này như một trường hợp. Cuốn sách của Niven [@niven1956, Chapter 10] có một chứng minh với nhiều chi tiết. Cuốn sách của Waldschmidt [@waldschmidt2000] dùng các định thức nội suy ngay từ đầu, và nó xét cả định lý sáu hàm mũ.
