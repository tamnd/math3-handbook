---
title: "Ghi chú"
source: content/N15-several-complex-variables/10-stein-manifolds/notes.md
source_hash: "ed9cf839"
translator: agent
reviewed_by: ""
---

## Lịch sử

Karl Stein đưa ra các đa tạp này năm 1951, trong một bài báo về bài toán Cousin thứ hai [@stein1951]. Tháng 5 năm 1952, Cartan phát biểu các Định lý A và B cho các đa tạp này trong xêmina của ông ở Paris và chứng minh chúng trong hai buổi báo cáo. Văn bản nói rằng một phần lớn của những tiến bộ kể từ bài báo năm 1950 của ông là nhờ Serre [@cartan1952]. Chứng minh dùng quy nạp theo số chiều thực của một hình lập phương, như trong @sec:stei-box. Tháng 6 năm 1952, Serre trình bày các ứng dụng trong cùng xêmina đó. Bài báo cáo của ông có @thm:stei-serre và khẳng định về $H^q(X, \mathbb{C})$ trong @cor:stei-topology [@serre1952].

Trường hợp đầu tiên của nguyên lý Oka xuất hiện sớm hơn. Năm 1939, Oka chỉ ra đối với các miền chỉnh hình rằng bài toán Cousin thứ hai có nghiệm chỉnh hình nếu nó có nghiệm liên tục. Grauert chứng minh trường hợp phân thớ vectơ năm 1958 [@grauert1958b]. Cùng năm đó, ông giải bài toán Levi cho các đa tạp [@grauert1958]. Bài tổng quan [@forstnericlarusson2011] kể lại lịch sử này và lịch sử về sau.

## Đi tiếp từ đây

@cor:stei-extension thác triển một hàm từ một siêu phẳng và không cho cận nào đối với kết quả. Chương 12 hỏi về cận tốt nhất. Chương đó cũng có một bó iđêan mạch lạc đến từ một trọng. Trong hình học đại số, các đa tạp afin có vai trò của các đa tạp Stein, và định lý Serre về các lược đồ afin tương ứng với Định lý B. G13 và G14 trình bày lý thuyết này. Trên một đa tạp compact có dạng Kähler, các nhóm $H^{p, q}(X)$ nói chung khác $0$, và chúng cho biết nhiều điều về tôpô. Đây là một chủ đề của G15.

## Sách khác

Hörmander có một chương về các đa tạp Stein và một chương về các bó mạch lạc trên chúng [@hormander1990]. Demailly định nghĩa các đa tạp Stein trong chương đầu của ông, với một điều kiện yếu hơn về việc tách các điểm, và chứng minh định lý Grauert bằng các đánh giá trong $L^2$ [@demailly2012].

## Lean

Mathlib có các đa tạp phức dưới dạng đa tạp trên $\mathbb{C}$, và @prop:stei-constant là `MDifferentiable.exists_eq_const_of_compactSpace` [@mathlib2026]. Đối đồng điều của bó trên một site là `CategoryTheory.Sheaf.H`. Theo như ta biết, ở đó không có định nghĩa nào của đa tạp Stein. Trước khi phát biểu được Định lý B, cần có các bó giải tích mạch lạc.
