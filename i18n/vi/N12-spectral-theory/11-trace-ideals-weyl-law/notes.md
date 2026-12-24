---
title: "Ghi chú"
source: content/N12-spectral-theory/11-trace-ideals-weyl-law/notes.md
source_hash: "349d76a2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1912, Weyl dùng phép kẹp với các hình vuông để chứng minh rằng các trị riêng của một màng cho biết diện tích của nó [@weyl1912]. Kết quả này trả lời một câu hỏi của các nhà vật lý về bức xạ trong một hốc. Carleman đưa ra chứng minh Tauber đầu tiên năm 1934, qua hàm Green [@carleman1934], và con đường của @sec:trid-weyl kết hợp ý tưởng ấy với định lý năm 1931 của Karamata [@karamata1931]. Bài báo năm 1966 của Kac [@kac1966] làm cho câu hỏi của @sec:trid-opening trở nên nổi tiếng. Gordon, Webb và Wolpert trả lời câu hỏi đó năm 1992 bằng hai miền phẳng không bằng nhau mà có cùng các trị riêng [@gordonwebbwolpert1992].

Ky Fan chứng minh bất đẳng thức của mình năm 1951 [@fan1951]. Birman và Schwinger tìm ra nguyên lý của họ một cách độc lập năm 1961 [@birman1961; @schwinger1961]. Cận theo $\int |V|^{3/2}$ được Rozenblum chứng minh năm 1972, Lieb năm 1976 và Cwikel năm 1977, bằng ba phương pháp khác nhau [@rozenblum1972; @lieb1976; @cwikel1977]. Berezin chứng minh cận cho $\sum_k (\lambda - \lambda_k)_+$ năm 1972 [@berezin1972], và Li và Yau tìm ra chứng minh ngắn bằng biến đổi Fourier năm 1983 [@liyau1983]. Ivrii tìm ra số hạng thứ hai của định luật Weyl năm 1980 [@ivrii1980]. Pólya nêu phỏng đoán của mình năm 1954 và chứng minh nó cho các miền lát được mặt phẳng năm 1961 [@polya1961]. Năm 2023, Filonov, Levitin, Polterovich và Sher chứng minh phỏng đoán này cho hình tròn, cho các hình quạt phẳng và cho bài toán Dirichlet trong các hình cầu ở mọi số chiều. Một phần của chứng minh dựa vào một bước được máy tính kiểm tra [@filonovlevitinpolterovichsher2023].

## Đi tiếp từ đây

N13 phát triển phép nội suy phức, công cụ đứng sau @thm:trid-kss, và phép nội suy các lớp Schatten. T11 gặp các vết thuộc một loại khác trong công thức vết Selberg, công thức này biểu diễn vết nhiệt của một mặt hyperbolic compact theo độ dài của các đường trắc địa đóng của nó.

## Sách khác

Simon [@simon2005], từ Chương 1 đến Chương 4, trình bày đầy đủ các lớp Schatten, vết và các toán tử $f(x) g(-i\nabla)$. Reed và Simon [@reedsimon1978] trình bày định luật Weyl trong Mục XIII.15 và cận Birman-Schwinger trong Mục XIII.3. Frank, Laptev và Weidl [@franklaptevweidl2022], Chương 3 và Chương 4, trình bày bất đẳng thức Berezin-Li-Yau và cận Cwikel-Lieb-Rozenblum với các hằng số cụ thể. Lieb và Loss [@liebloss2001], Chương 12, dùng nguyên lý Birman-Schwinger.

## Mathlib

Mathlib [@mathlib2026] có vết của một ánh xạ tuyến tính trên một không gian hữu hạn chiều, `LinearMap.IsSymmetric.trace_eq_sum_eigenvalues`, được dùng trong @exr:trid-lean-trace. Nó cũng có các giá trị kỳ dị của một ánh xạ tuyến tính giữa các không gian hữu hạn chiều có tích trong, `LinearMap.singularValues`. Nó không có các lớp Schatten trong số chiều vô hạn, không có định lý Karamata và không có định luật Weyl.
