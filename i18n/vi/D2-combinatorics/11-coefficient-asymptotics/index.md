---
title: "Tiệm cận của các hệ số: cực điểm, điểm yên ngựa và cái nhìn đầu tiên về giải tích kỳ dị"
source: content/D2-combinatorics/11-coefficient-asymptotics/index.md
source_hash: "e002e52a"
translator: agent
reviewed_by: ""
---

Các phân hoạch tập hợp có thứ tự của $[n]$ có hàm sinh mũ $1/(2 - e^x)$ theo Chương 8, và số lượng của chúng là $1, 1, 3, 13, 75, 541, 4683$. Công thức $n!/\bigl(2 (\log 2)^{n+1}\bigr)$ cho $540.9985$ với $n = 5$ và $102{,}247{,}563.005$ với $n = 10$, trong khi giá trị đúng là $102{,}247{,}563$. Công thức đến từ một điểm: điểm $x = \log 2$, nơi mẫu số $2 - e^x$ bằng không. @fig:acf-opening cho thấy độ lớn của $1/(2 - e^z)$ trên mặt phẳng phức, với một đỉnh nhọn tại mỗi không điểm của mẫu số.

::: figure fig:acf-opening {fig=d2-acf-opening width=1.0}
Độ lớn $\lvert 1/(2 - e^z) \rvert$ trên một phần của mặt phẳng phức, cắt ở độ cao 3, vẽ như một bản đồ địa hình nổi. Các đỉnh nhọn là các cực điểm $\log 2 + 2 \pi i k$. Đỉnh tại $\log 2$ trên trục thực được tô màu: nó gần 0 nhất và cho tốc độ tăng của các hệ số. Các đỉnh tiếp theo cách 0 khoảng $6.32$, và chúng cho sai số nhỏ.
:::

Chương này tìm tốc độ tăng của các hệ số của một hàm sinh từ chính hàm đó. Hai nguyên lý dẫn dắt nó. Vị trí của các điểm kỳ dị gần 0 nhất cho tốc độ tăng mũ, như $(1/\log 2)^n$ ở trên. Bản chất của các điểm kỳ dị này cho thừa số tăng chậm hơn, như $n^{-3/2}$ trong các số Catalan $C_n \sim 4^n / (\sqrt{\pi} \, n^{3/2})$. Khi hàm không có điểm kỳ dị nào, như $e^x$ hay $e^{e^x - 1}$, một điểm yên ngựa thế chỗ cho điểm kỳ dị.

Chương này là cái nhìn đầu tiên về tổ hợp giải tích. Các phần sơ cấp của nó chỉ cần chuỗi với các số hạng dương, và chúng chứng minh các chặn trên chặt như $p(n) \le e^{\pi \sqrt{2n/3}}$. Ba mục Liên kết dùng giải tích của N1 để phát biểu các định lý đầy đủ: bán kính hội tụ, phương pháp điểm yên ngựa và định lý chuyển cho căn bậc hai.

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm tốc độ tăng mũ của một dãy từ hàm sinh của nó, và so sánh các tỉ số $a_{n+1}/a_n$ với nó;
- tìm dạng tiệm cận của các hệ số của một hàm hữu tỉ và của một hàm có một cực điểm đơn gần 0 nhất;
- chặn một hệ số bởi $A(r)/r^n$ và chọn $r$ tốt nhất, tức là điểm yên ngựa;
- ước lượng một hệ số bằng phương pháp điểm yên ngựa, và nhận được công thức Stirling cùng tốc độ tăng của các số Bell và các phép đối hợp;
- đọc ra tốc độ tăng của các số Catalan, Motzkin và Schröder từ một điểm kỳ dị căn bậc hai;
- chứng minh rằng $\log p(n) \le \pi \sqrt{2n/3}$, và so sánh $p(n)$ chính xác với công thức của Hardy và Ramanujan.

## Kiến thức cần có

Từ D1 bạn cần các [[formal-power-series|chuỗi lũy thừa hình thức]], các [[catalan-number|số Catalan]] (Chương 7), các [[bell-number|số Bell]] (Chương 8) và [[big-o-notation|ký hiệu O lớn]] của Chương 16. Từ cuốn sách này bạn cần các số phân hoạch của Chương 5 và tốc độ tăng của các hàm hữu tỉ của Chương 6. Bạn cũng cần các [[motzkin-number|số Motzkin]] và [[schroeder-number|số Schröder]], các [[unlabelled-rooted-tree|cây có gốc]] của Chương 7, và các hàm sinh mũ của Chương 8. Các mục sơ cấp dùng hàm mũ và hàm logarit thực của kệ sách phổ thông và số phức. Các mục Liên kết dùng giới hạn, chuỗi lũy thừa và tích phân từ N1.
