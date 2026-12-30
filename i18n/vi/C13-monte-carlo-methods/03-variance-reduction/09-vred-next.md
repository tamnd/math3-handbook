---
title: "Tiếp theo là gì"
source: content/C13-monte-carlo-methods/03-variance-reduction/09-vred-next.md
source_hash: "9ea00470"
translator: agent
reviewed_by: ""
---

Mọi phương pháp của chương này đều rút các điểm từ $\pi$, hoặc từ các mảnh $\pi_k$ của $\pi$ với trọng số đã biết. Cặp đối nghịch và siêu lập phương Latin thay đổi cách các điểm phụ thuộc vào nhau, các tầng thay đổi nơi các điểm rơi vào, còn biến điều khiển và việc lấy điều kiện thay đổi hàm mà ta lấy trung bình. Không phương pháp nào giúp được nhiều với một biến cố hiếm, khi $f$ bằng 0 tại hầu hết mọi mẫu.

Chương 4 thay đổi chính phân phối. Lấy mẫu quan trọng rút các mẫu từ một phân phối mới $q$ và hiệu chỉnh mỗi giá trị của $f$ bằng trọng số $\pi/q$. Với một $q$ tốt, biến cố hiếm trở nên thường gặp, và phần đuôi $\mathbb{P}(Z > 5)$ của @sec:mcin-cost chỉ tốn vài nghìn mẫu. Chương 4 cũng chỉ ra rằng một $q$ tồi có thể làm phương sai vô hạn. Chương 5 trở lại các tầng của chương này và thay các điểm ngẫu nhiên bằng các điểm trải ra đều đặn theo mọi tọa độ cùng một lúc.

::: check chk:vred-next

1. Phương pháp nào của chương này rút các điểm từ một phân phối khác $\pi$, và nó hiệu chỉnh điều này như thế nào?
2. Một biến cố hiếm nằm trong một miền nhỏ đã biết. Phân tầng có thể giúp như thế nào? Vì sao nó không giúp được khi ta không biết miền đó?
:::
