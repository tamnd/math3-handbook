---
title: Ánh xạ liên tục giữa các không gian mêtric
source: content/N3-real-analysis/05-continuous-maps/index.md
source_hash: "0b99a557"
translator: agent
reviewed_by: ""
---

Trong N1, một hàm $f$ trên một tập số thực là liên tục tại $x$ khi $f(x')$ gần $f(x)$ với mọi $x'$ gần $x$. Chữ “gần” chỉ cần một khoảng cách, nên cùng định nghĩa đó dùng được cho một ánh xạ giữa hai không gian mêtric bất kỳ. Chương này thực hiện bước đó. Một ánh xạ là liên tục tại $x$ khi mỗi hình cầu quanh $f(x)$ chứa ảnh của một hình cầu nào đó quanh $x$, như trong @fig:mcont-opening.

::: figure fig:mcont-opening {fig=n3-mcont-opening width=1}
Một ánh xạ $f$ từ một không gian mêtric $X$ vào một không gian mêtric $Y$, liên tục tại điểm $x$. Đường tròn nét đứt bao hình cầu bán kính $\varepsilon$ quanh $f(x)$. Hình tròn tô màu bên trái là hình cầu bán kính $\delta$ quanh $x$, và ảnh của nó, hình bầu dục tô màu bên phải, nằm trong hình cầu quanh $f(x)$.
:::

Các ví dụ mới là các ánh xạ trên các không gian hàm. Phép lấy giá trị tại một điểm và tích phân là các ánh xạ từ $C[a, b]$ vào $\mathbb{R}$, và chúng có liên tục hay không phụ thuộc vào mêtric trên $C[a, b]$. Sau đó chương chỉ ra rằng tính liên tục chỉ phụ thuộc vào các tập mở. Điều này dẫn tới các ánh xạ làm khớp các tập mở của hai không gian, tức là các phép đồng phôi, và tới các tính chất mà chúng giữ nguyên.

Trên các không gian compact, các ánh xạ liên tục hành xử như trên khoảng đóng $[a, b]$ của N1. Chúng biến các tập compact thành các tập compact, các hàm thực đạt một giá trị lớn nhất và một giá trị nhỏ nhất, và tính liên tục là đều. Chương đo tính liên tục đều bằng môđun liên tục, và xét các ánh xạ Lipschitz và Hölder, với chúng môđun liên tục là một lũy thừa của bước. Chương kết thúc với một hàm bằng $0$ trên một tập đóng và bằng $1$ trên một tập đóng khác, dựng từ các khoảng cách tới hai tập đó.

## Mục tiêu

Sau chương này, bạn có thể:

- chứng minh rằng một ánh xạ giữa các không gian mêtric là liên tục, bằng hình cầu, bằng dãy, hoặc bằng nghịch ảnh của các tập mở;
- xác định hai không gian mêtric có đồng phôi hay không trong các trường hợp đơn giản, và phân biệt các tính chất tô pô với các tính chất khác;
- chứng minh rằng một ánh xạ liên tục biến các tập compact thành các tập compact, và dùng điều này cho giá trị lớn nhất, giá trị nhỏ nhất và ánh xạ ngược;
- chứng minh định lý Heine và Cantor trên một không gian mêtric compact, và xác định một ánh xạ có là Lipschitz hay liên tục Hölder hay không;
- tính môđun liên tục của một hàm, bằng tay hoặc từ các mẫu;
- dựng một hàm liên tục tách hai tập đóng rời nhau.

## Kiến thức cần có

Từ Chương 1, bạn cần không gian mêtric, hình cầu, khoảng cách tới một tập, không gian $C[a, b]$ với hai mêtric của nó, và các mêtric tích (@def:ms-metric-space, @def:ms-ball, @def:ms-distance-to-set, @prop:ms-distance-to-set-lipschitz, @prop:ms-l1-distance, @def:ms-product-metric). Từ Chương 2, bạn cần tập mở và tập đóng, giới hạn, bao đóng, các mêtric tương đương và các không gian con (@def:mtop-open-set, @def:mtop-closed-set, @def:mtop-limit, @thm:mtop-closed-sequential, @def:mtop-closure, @def:mtop-equivalent-metrics, @prop:mtop-relatively-open). Từ Chương 4, bạn cần tập compact, tính compact theo dãy và số Lebesgue (@def:cpt-compact, @thm:cpt-sequential-equivalence, @prop:cpt-closed-bounded, @prop:cpt-closed-subset, @thm:cpt-lebesgue-number). Từ N1, bạn cần tính liên tục và tính liên tục đều của các hàm thực, định lý giá trị lớn nhất nhỏ nhất và định lý giá trị trung gian (@def:continuous-at, @def:uniformly-continuous, @thm:extreme-value, @thm:heine-cantor, @thm:intermediate-value).
