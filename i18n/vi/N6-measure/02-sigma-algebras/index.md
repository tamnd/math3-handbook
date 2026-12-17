---
title: "σ-đại số và độ đo"
source: content/N6-measure/02-sigma-algebras/index.md
source_hash: "74a19804"
translator: agent
reviewed_by: ""
---

Lấy tám điểm chia thành ba ô như trong @fig:salg-opening, và giả sử ta chỉ nhìn thấy ô chứa một điểm. Khi đó các tập mà ta quyết định được là tám hợp của các ô, và chúng đóng với phép lấy phần bù và phép hợp. Một độ đo cần một họ tập như thế, với hợp đếm được thay cho hợp. Chương 1 đã chỉ ra rằng họ này không thể là mọi tập con của $\mathbb{R}$ nếu độ dài phải cộng tính đếm được và bất biến qua phép tịnh tiến.

::: figure fig:salg-opening {fig=n6-salg-opening width=0.95}
Trái: tập $X = \{1, \dots, 8\}$ chia thành các ô $A = \{1, 2, 3\}$, $B = \{4, 5\}$ và $C = \{6, 7, 8\}$. Phải: $8$ hợp của các ô, với một đoạn nối từ mỗi hợp lên mỗi hợp có thêm một ô.
:::

Chương này xây dựng ngôn ngữ cho phần còn lại của tập sách. Một σ-đại số là một họ tập đóng với phép lấy phần bù và hợp đếm được (@sec:salg-algebras). σ-đại số nhỏ nhất chứa các tập mở cho ta các tập Borel (@sec:salg-generated). Một độ đo là một kích thước cộng tính đếm được trên một σ-đại số, và tính cộng tính đếm được cho ta tính liên tục mà các giới hạn cần đến (@sec:salg-measures). Các tập có độ đo không dẫn tới độ đo đầy đủ và phép bổ sung (@sec:salg-complete). Sau đó định lý π-λ của @sec:salg-pi-lambda chứng minh rằng một độ đo được xác định bởi giá trị của nó trên một họ tập nhỏ, chẳng hạn các khoảng $(a, b]$ (@sec:salg-uniqueness).

## Mục tiêu

Sau chương này bạn có thể:

- quyết định một họ tập có phải là một đại số, một σ-đại số, một π-hệ hay một hệ Dynkin hay không, và liệt kê σ-đại số sinh bởi một họ hữu hạn thông qua các nguyên tử của nó;
- nêu vài họ sinh ra các tập Borel của $\mathbb{R}$ và của $\mathbb{R}^n$, và viết một tập mở của $\mathbb{R}^n$ thành một hợp đếm được của các hộp nhị phân;
- kiểm tra rằng một hàm trên một σ-đại số là một độ đo, và làm việc với độ đo đếm, độ đo Dirac và tổng của các khối lượng điểm;
- dùng tính đơn điệu, tính cộng tính dưới đếm được và tính liên tục từ dưới và từ trên, và đưa ra phản ví dụ khi độ đo vô hạn;
- xây dựng bổ sung của một độ đo;
- chứng minh định lý π-λ, và dùng nó để chỉ ra rằng hai độ đo bằng nhau.

## Kiến thức cần có

Từ F1 bạn cần tập lũy thừa (@def:power-set), các tập đếm được (@def:countable, @prop:card-countable-union, @thm:rationals-countable) và định lý Cantor (@thm:cantor-power-set). Từ G1 bạn cần không gian tôpô (@def:tsp-topology). Từ N3 bạn cần các tập mở của $\mathbb{R}$ như là hợp của các khoảng (@exr:mtop-open-sets-of-r), các tập $G_\delta$ và $F_\sigma$ (@def:baire-g-delta, @def:baire-f-sigma, @prop:baire-rationals), và các tập có độ đo không (@def:leb-measure-zero, @def:leb-almost-everywhere). Từ Chương 1 bạn cần danh sách mong muốn cho một độ dài và tập Vitali.
