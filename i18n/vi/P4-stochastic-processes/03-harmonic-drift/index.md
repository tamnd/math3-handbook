---
title: Hàm điều hòa, martingale và các tiêu chuẩn Foster-Lyapunov
source: content/P4-stochastic-processes/03-harmonic-drift/index.md
source_hash: "a5ea332f"
translator: agent
reviewed_by: ""
---

Một người phục vụ tiếp một khách hàng trong mỗi đơn vị thời gian, và trung bình có $\rho$ khách hàng mới đến trong khoảng thời gian đó. Với $\rho < 1$, một hàng chờ gồm $x$ khách hàng cần thời gian trung bình $x/(1 - \rho)$ để hết người, bất kể các chi tiết khác của dòng khách đến ra sao. Chương này chứng minh điều đó bằng một phép tính ngắn: từ $x \ge 1$, thay đổi trung bình của hàng chờ trong một bước là $\rho - 1$. Cũng phép tính đó chứng tỏ rằng hàng đợi có một phân phối dừng, dù nó không bao giờ tìm ra phân phối này.

Chương 2 giải quyết những câu hỏi như vậy bằng các độ đo bất biến. Một độ đo bất biến là nghiệm của một hệ vô hạn phương trình, và với nhiều xích không có công thức nào giải được hệ đó. Chương này thay các phương trình bằng các bất đẳng thức. Ta chọn một hàm $V$ của trạng thái và xét thay đổi trung bình của nó trong một bước. Dấu của thay đổi này bên ngoài một tập hữu hạn quyết định xích là tạm thời, hồi quy hay hồi quy dương (@fig:drift-map). Các martingale của P3 biến bất đẳng thức cho một bước thành một khẳng định về toàn bộ quỹ đạo.

::: figure fig:drift-map {fig=p4-drift-map width=1.0}
Toàn bộ chương trong một sơ đồ. Mỗi hàng có một hàm của trạng thái ở bên trái và điều mà hàm đó chứng minh ở bên phải, còn ghi chú ở mũi tên nêu điều kiện bổ sung hoặc phương pháp. Ở đây $F$ là một tập hữu hạn các trạng thái, và độ trôi của một hàm là thay đổi trung bình của nó trong một bước. Ba hàng màu xanh dùng độ trôi của một hàm $V \ge 0$.
:::

Các ví dụ Go nêu một hạt giống $s$ cho bộ sinh `rand.New(rand.NewPCG(s, 2026))` của Go. Các chương trình vẽ hình dùng bộ sinh của numpy, nên các mẫu của chúng khác với các mẫu của các ví dụ Go.

## Mục tiêu

Sau chương này, bạn có thể:

- viết một xác suất chạm hoặc một thời gian chạm trung bình dưới dạng nghiệm không âm nhỏ nhất của một hệ tuyến tính, và tính nó kèm một cận sai số;
- dùng các martingale trên không âm để phân định giữa tính hồi quy và tính tạm thời;
- chứng minh bằng một hàm thử rằng bước ngẫu nhiên trên $\mathbb{Z}^d$ là tạm thời khi $d \ge 3$;
- tìm độ trôi của một hàm, và dùng nó để chứng minh tính hồi quy và tính hồi quy dương;
- chặn các thời gian chạm trung bình và các trung bình dừng bằng độ trôi, không cần đến phân phối dừng.

## Kiến thức cần có

Từ P1 bạn cần các [[recurrent-state|trạng thái hồi quy]] và [[transient-state|trạng thái tạm thời]], cùng các xác suất chạm của Chương 12. Từ P3 bạn cần [[stopping-time|thời điểm dừng]] và đẳng thức Wald (Chương 10), các [[supermartingale|martingale trên]] và sự hội tụ của chúng (các Chương 10 và 11), và [[strong-markov-property|tính Markov mạnh]] (Chương 12). Từ Chương 2 bạn cần thời điểm chạm $\tau_A$, thời điểm quay lại $\tau_x^+$, và định lý gắn tính hồi quy dương với các phân phối dừng (@thm:cmc-positive-recurrence).
