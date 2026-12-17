---
title: Kỳ vọng như một tích phân và các định lý hội tụ
source: content/P3-probability-theory/02-expectation-integral/index.md
source_hash: "7fb7ea5d"
translator: agent
reviewed_by: ""
---

Cho $U$ có phân phối đều trên $(0, 1)$ và đặt $X_n = n \, \mathbf{1}\{U < 1/n\}$. Với mỗi $n$, kỳ vọng là $\mathbb{E}[X_n] = n \cdot \frac1n = 1$. Với mỗi $U > 0$ cố định, $X_n = 0$ ngay khi $n > 1/U$, nên $X_n \to 0$ hầu chắc chắn. Giới hạn có kỳ vọng $0$, còn kỳ vọng của các $X_n$ vẫn giữ ở $1$. @fig:pexp-opening cho thấy khối lượng đi đâu. Mỗi $X_n$ là một khối có diện tích $1$, ngày càng cao hơn và hẹp hơn, và trong một mô phỏng, tỉ lệ các điểm có $X_n > 0$ giảm như $1/n$, trong khi trung bình mẫu vẫn ở gần $1$.

::: figure fig:pexp-opening {fig=p3-pexp-opening width=1.0 panels=2}
Các gai $X_n = n \, \mathbf{1}\{U < 1/n\}$. (a) Xem như các hàm trên không gian mẫu $(0, 1)$, $X_2$, $X_4$ và $X_8$ là các khối có diện tích $1$. (b) Trên $4000$ điểm mô phỏng với hạt giống $1$, tỉ lệ các điểm có $X_n > 0$ giảm như $1/n$, và trung bình mẫu của $X_n$ nhảy quanh mức $1$.
:::

Vậy giới hạn của các biến ngẫu nhiên và giới hạn của các kỳ vọng của chúng có thể khác nhau. Chương này cho biết khi nào chúng bằng nhau. Kỳ vọng của P1 là tích phân của N6 theo xác suất, nên các định lý hội tụ đơn điệu và hội tụ bị chặn của N6 áp dụng được ngay. Ý tưởng mới của xác suất là tính khả tích đều: một họ biến ngẫu nhiên khả tích đều khi không có phần nào của kỳ vọng thoát ra các giá trị lớn, như điều xảy ra với các gai. Với khái niệm này, định lý Vitali cho biết chính xác khi nào hội tụ theo xác suất kéo theo sự hội tụ của các kỳ vọng.

Chương này có thêm bốn công cụ. Công thức đổi biến tính một kỳ vọng trên không gian mẫu hoặc theo phân phối. Các bất đẳng thức Markov, Jensen, Hölder và Lyapunov so sánh các mômen. Bốn kiểu hội tụ của P1 và N6 gặp nhau trong một sơ đồ, với một phản ví dụ cho mỗi mũi tên không đúng. Cuối cùng, một mật độ $Z$ biến một xác suất thành một xác suất khác, và một đồng xu cân đối trở thành một đồng xu lệch; Chương 8 dùng điều này để nghiên cứu các biến cố hiếm. Một gói Go tính từng ví dụ với các hạt giống cố định.

## Mục tiêu

Sau chương này, bạn có thể:

- tính một kỳ vọng như một tích phân trên không gian mẫu hoặc theo phân phối, và chứng minh công thức đổi biến bằng quy trình chuẩn;
- dùng các bất đẳng thức Markov, Chebyshev, Jensen, Hölder và Lyapunov, và công thức đuôi cho kỳ vọng;
- quyết định xem có thể đổi chỗ giới hạn và kỳ vọng hay không, nhờ hội tụ đơn điệu, hội tụ bị chặn hoặc tính khả tích đều;
- kiểm tra tính khả tích đều của một họ bằng các kỳ vọng đuôi, bằng một cận trong $L^p$ hoặc bằng tiêu chuẩn de la Vallée Poussin;
- vẽ sơ đồ các kiểu hội tụ, với một phản ví dụ cho mỗi mũi tên không đúng;
- đổi xác suất bằng một mật độ và tính các kỳ vọng theo xác suất mới.

## Kiến thức cần có

Từ P1, bạn cần kỳ vọng và các bất đẳng thức của nó (Chương 4) và ba kiểu hội tụ (Chương 10). Từ N6, bạn cần tích phân (Chương 5), các định lý hội tụ và tính khả tích đều (Chương 6), định lý Tonelli (Chương 7) và các không gian $L^p$ cùng các bất đẳng thức Hölder và Jensen (Chương 8). @sec:pexp-change-measure nhắc lại định lý Radon-Nikodym của N6, Chương 9. Từ Chương 1, bạn cần biến ngẫu nhiên, phân phối của chúng và phép biến đổi phân vị.
