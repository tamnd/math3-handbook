---
title: "Ghi chú"
source: content/N12-spectral-theory/07-perturbation-theory/notes.md
source_hash: "b3f5aef4"
translator: agent
reviewed_by: ""
---

## Lịch sử

Schrödinger đưa ra chuỗi nhiễu loạn của cơ học lượng tử trong bài thứ ba của loạt bài năm 1926, và dùng nó để tính hiệu ứng Stark của hiđrô [@schrodinger1926c]. Rellich làm cho chuỗi này chặt chẽ trong năm bài báo bắt đầu từ năm 1937 [@rellich1937]. Bài thứ nhất xét các họ giải tích gồm các toán tử bị chặn, và một phần sau có điều kiện về cận tương đối của @thm:krel-kato-rellich. Kato đưa ra các điều kiện để chuỗi hội tụ, với một cận dưới cho bán kính hội tụ, nhờ tích phân chu tuyến của giải thức [@kato1949b]. Năm 1951, ông chứng minh rằng các toán tử Hamilton của nguyên tử là tự liên hợp, nhờ định lý ngày nay mang tên ông và Rellich [@kato1951]. Hardy chứng minh dạng rời rạc của bất đẳng thức của mình năm 1920 và phát biểu dạng cho tích phân [@hardy1920]; phép chứng minh dạng này và dạng trong $\mathbb{R}^n$ có sau đó. Bender và Wu tìm ra độ tăng của chuỗi của dao động tử phi điều hòa năm 1969 [@benderwu1969]. Bài tổng quan của Simon [@simon1991] kể lại câu chuyện của năm mươi năm sau Rellich.

## Đi tiếp từ đây

Chương 8 chứng minh rằng $H(\beta)$ của @eq:krel-anharmonic có giải thức compact và nghiên cứu phổ cốt yếu của $-\Delta + V$, là phổ không thay đổi dưới các nhiễu loạn compact tương đối. Chương 10 tìm các trạng thái liên kết của hiđrô. Quyển C14 dùng @exr:krel-atoms cho nguyên tử và phân tử. Công thức Trotter (@thm:ston-trotter) áp dụng được cho $-\Delta + V$ với các thế của @thm:krel-kato.

## Sách khác

[@kato1966, Chapters IV, V, VII and VIII] là tài liệu tham khảo chuẩn, với các họ giải tích ở chương VII và các chuỗi tiệm cận cùng sự hội tụ của giải thức ở chương VIII. [@reedsimon1975, Sections X.2 and X.4] chứng minh định lý Kato-Rellich và định lý KLMN rồi áp dụng chúng cho các toán tử Schrödinger, và [@reedsimon1978, Chapter XII] xét các họ giải tích, dao động tử phi điều hòa và hiệu ứng Stark. [@teschl2014] trình bày cận tương đối và sự hội tụ của giải thức ở chương 6, và các toán tử Schrödinger một hạt, trong đó có hiđrô, ở chương 10.

Mathlib có các toán tử compact, `IsCompactOperator`, và cận của phổ `spectrum.subset_closedBall_norm` trong đại số Banach. Nó không có toán tử không bị chặn với cận tương đối, không có phép chiếu Riesz cho toán tử đóng, và không có định lý Kato-Rellich [@mathlib2026]. @exr:krel-lean-step chứng minh bất đẳng thức thực đứng sau phần 1 của @prop:krel-relative-resolvent.
