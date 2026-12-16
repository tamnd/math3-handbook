---
title: Ghi chú
source: content/P2-statistics/09-bootstrap/notes.md
source_hash: "e51523db"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bradley Efron đưa ra bootstrap năm 1979, trong một bài báo có tựa đề “Bootstrap methods: another look at the jackknife” [@efron1979]. Bài báo mở đầu bằng phương pháp jackknife của Quenouille và Tukey, và trình bày bootstrap như một cách để hiểu nó: hóa ra jackknife là một xấp xỉ tuyến tính của bootstrap [@efron1979, p. 1]. Ví dụ đầu tiên của bài là trung vị. Mục 3 tính chính xác phân phối bootstrap của một trung vị mẫu, bằng công thức nhị thức của @exr:boot-efron-median, cho một mẫu cỡ 13, và chỉ ra rằng ước lượng jackknife của phương sai của nó không vững [@efron1979, Section 3]. Cái tên được chọn gợi nhớ đến Nam tước Munchausen, người tự kéo mình lên bằng quai giày của chính mình [@efron2016, Section 10.6].

Phương pháp jackknife lâu đời hơn. Quenouille đưa ra ước lượng bỏ một của độ chệch, và năm 1956 ông mở rộng nó để khử cả độ chệch bậc $\frac{1}{n^2}$ [@quenouille1956]. Năm 1958, Tukey nhận ra rằng cùng các phép tính đó ước lượng được một sai số chuẩn, và ông đặt tên cho phương pháp là jackknife (con dao nhíp), một công cụ thô sơ nhưng tiện dùng cho nhiều việc [@efron2016, Section 10.6].

Lý thuyết theo sau rất nhanh. Năm 1981, Bickel và Freedman chứng minh rằng bootstrap hợp lệ tiệm cận với nhiều thống kê, trong đó có các thống kê t, các quá trình thực nghiệm và quá trình phân vị và các phiếm hàm von Mises, và họ đưa ra các phản ví dụ [@bickel1981]. @thm:boot-mean-consistent là kết quả đơn giản nhất trong số các kết quả của họ, và @thm:boot-max-fails là một phản ví dụ cùng loại.

## Đi tiếp từ đây

Chương 10 lấy mẫu lại trong hồi quy, hoặc các cặp $(x_i, y_i)$ hoặc các phần dư. Một chuỗi thời gian cần các mẫu lấy lại gồm cả khối, vì các lần rút đơn lẻ phá hủy sự phụ thuộc. P7 trình bày bootstrap bằng ngôn ngữ của các phiếm hàm thống kê, với các khai triển Edgeworth giải thích vì sao khoảng bootstrap-t có sai số phủ nhỏ hơn khoảng phân vị. Từ P15 đến P18 lấy mẫu lại ở những nơi các công thức không với tới. Trong học máy, bagging lấy trung bình các dự báo của những mô hình được khớp trên nhiều mẫu lấy lại, và kiểm định chéo bỏ đi các phần của dữ liệu, như jackknife làm.

## Đọc thêm

Efron và Hastie (2016) trình bày bootstrap và jackknife ở Chương 10 và các khoảng tin cậy bootstrap ở Chương 11, kèm lịch sử và nhiều ví dụ [@efron2016]. Wasserman (2004) trình bày các phiếm hàm thống kê và bootstrap trong hai chương ngắn [@wasserman2004].

## Lean

@thm:boot-distinct-resamples là bổ đề sao và vạch `Sym.card_sym_eq_choose`, cho kiểu `Sym (Fin n) n` của các đa tập cỡ $n$. Giới hạn trong @thm:boot-max-fails suy ra từ `Real.tendsto_one_add_div_pow_exp`, cho $(1 + \frac tn)^n \to e^t$, với $t = -1$. Luật mạnh số lớn, dùng trong chứng minh của @thm:boot-mean-consistent, là `ProbabilityTheory.strong_law_ae`. Mathlib chưa có cận Berry-Esseen. Mô-đun `Math3/P2/Ch09Bootstrap.lean` sẽ định nghĩa phân phối bootstrap của một thống kê cho một mẫu hữu hạn, và chứng minh @thm:boot-max-fails và @thm:boot-jackknife-bias; @thm:boot-mean-consistent chờ một cận Berry-Esseen.
