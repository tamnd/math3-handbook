---
title: "Xấp xỉ Diophantus theo độ đo và định lý Duffin-Schaeffer"
source: content/T8-diophantine-approximation/11-metric-approximation/index.md
source_hash: "d5942de2"
translator: agent
reviewed_by: ""
---

Hãy chọn ngẫu nhiên một số thực. Các phân số xấp xỉ nó tốt đến mức nào? Các chương trước nghiên cứu những số cho trước, như $e$ hay $\sqrt[3]2$, và ở đó các câu hỏi đều khó. Với hầu mọi số, câu trả lời là đầy đủ: một chuỗi quyết định chúng. @fig:dmet-union cho thấy hai chuỗi. Các khoảng của chuỗi thứ nhất phủ ngày càng nhiều phần của $[0, 1)$, còn các khoảng của chuỗi thứ hai chỉ phủ khoảng một phần ba với các mẫu số đến $1000$.

::: figure fig:dmet-union {fig=t8-dmet-union width=0.85}
Độ đo của hợp các khoảng có bán kính $\frac1{q^2\log q}$ (đường cong trên) và $\frac1{q^2(\log q)^2}$ (đường cong dưới) quanh các phân số tối giản có mẫu số từ $10$ đến $Q$, với $Q \leq 1000$. Các đường nét đứt là tổng của các độ dài.
:::

Ta chứng minh định lý Duffin-Schaeffer, và phát biểu định lý Koukoulopoulos-Maynard, định lý quyết định câu hỏi này cho mọi hàm. Sau đó ta nhìn vào bên trong các tập có độ đo không. Một tập Cantor cho ta số chiều của chúng, và một trò chơi với hai người chơi cho thấy rằng một tập có độ đo không có thể có điểm chung với mọi tập tịnh tiến của nó. Các mục cuối nghiên cứu nhiều số cùng một lúc.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định bằng một chuỗi xem hầu mọi số có vô hạn xấp xỉ với một chất lượng cho trước hay không;
- chứng minh rằng câu trả lời luôn là “hầu mọi” hoặc “hầu như không có”;
- tính số chiều Hausdorff của tập các số có một cấp xấp xỉ cho trước;
- chơi trò chơi Schmidt cho các số xấp xỉ kém;
- chứng minh định lý Khinchin-Groshev với ít nhất hai biến.

## Kiến thức cần có

Từ N6, bạn cần bổ đề Borel-Cantelli (@prop:mct-borel-cantelli), các điểm mật độ (@thm:ldiff-density) và nguyên lý phân bố khối lượng (@thm:haus-mass-distribution). Từ T1, bạn cần hàm $\varphi$ và trung bình các giá trị của nó (@prop:arf-phi-sum). Các Chương 1 đến 3 đã cho các hệ xấp xỉ kém (@def:dgeo-bad), số mũ vô tỉ (@def:dcfr-irrationality-exponent) và các số Liouville.
