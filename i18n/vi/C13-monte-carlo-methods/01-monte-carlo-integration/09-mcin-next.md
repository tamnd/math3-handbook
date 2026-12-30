---
title: "Tiếp theo là gì"
source: content/C13-monte-carlo-methods/01-monte-carlo-integration/09-mcin-next.md
source_hash: "2c44ef05"
translator: agent
reviewed_by: ""
---

Chương này giả thiết hai điều: ta rút được các mẫu độc lập từ $\pi$, và ta chấp nhận hằng số $\sigma$. Phần còn lại của cuốn sách bỏ dần từng giả thiết một.

- Chương 2 tạo ra các mẫu. Nó biến các bit ngẫu nhiên thành các số đều, và biến các số đều thành các mẫu từ phân phối chuẩn, phân phối gamma và các phân phối khác.
- Chương 3 làm $\sigma$ nhỏ đi với cùng các mẫu: cặp đối nghịch, biến điều khiển, phân tầng và lấy điều kiện. Phân tầng đạt tốc độ $n^{-1/2 - 1/d}$ của @sec:mcin-randomized trên các hàm Lipschitz.
- Chương 4 đổi phân phối của các mẫu. Lấy mẫu quan trọng biến biến cố hiếm $\mathbb{P}(Z > 5)$ của @sec:mcin-cost thành một phép tính với vài nghìn mẫu.
- Chương 5 thay các điểm ngẫu nhiên bằng các điểm trải ra đều đặn. Với hàm dưới dấu tích phân trơn, sai số giảm nhanh hơn $n^{-1/2}$.
- Chương 6 bỏ tính độc lập. Khi chỉ biết $\pi$ sai khác một hằng số, một xích Markov có phân phối dừng $\pi$ cho các mẫu. Các chương sau nó chứng minh một luật số lớn và một định lý giới hạn trung tâm cho các trung bình theo xích.

Các công cụ của chương này trở lại trong từng chương đó. Phương sai nhân chi phí so sánh các phương pháp, khoảng của @thm:mcin-clt-interval cho các thanh sai số, và một quy tắc dừng quyết định độ dài của một lần chạy.

::: check chk:mcin-next

1. Chương 6 bỏ giả thiết nào của chương này?
2. Công cụ nào của chương này quyết định giữa hai phương pháp giảm phương sai có chi phí khác nhau?
:::
