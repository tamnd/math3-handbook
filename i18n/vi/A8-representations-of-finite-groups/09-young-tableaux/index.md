---
title: "Bảng Young và môđun Specht"
source: content/A8-representations-of-finite-groups/09-young-tableaux/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Chương 8 đã tìm được một đặc trưng bất khả quy $\chi^\lambda$ của $S_n$ cho mỗi phân hoạch $\lambda$ của $n$, như là thành phần chung của $\xi^\lambda$ và $\varepsilon\xi^{\lambda'}$. Chương đó chưa cho một biểu diễn có đặc trưng này. Ta có thể viết ra một môđun cho $\chi^\lambda$, cùng một cơ sở và các ma trận tường minh không? Chương 8 cũng thấy rằng bậc $\chi^\lambda(1)$ có vẻ bằng số $f^\lambda$ cách điền vào biểu đồ của $\lambda$ các số $1, \dots, n$ sao cho các hàng và các cột tăng dần. @fig:ytab-opening cho thấy năm cách điền như vậy của $(3, 2)$, và $\chi^{(3, 2)}(1) = 5$.

::: figure fig:ytab-opening {fig=a8-ytab-opening width=0.95}
Năm bảng Young chuẩn có hình dạng $(3, 2)$. Trong mỗi bảng, các số tăng dần dọc theo các hàng và xuôi xuống các cột. Chương này dựng một môđun cho $\chi^{(3, 2)}$ với một vectơ cơ sở cho mỗi bảng trong năm bảng này.
:::

Câu trả lời là môđun Specht $S^\lambda$. Nó nằm trong môđun hoán vị $M^\lambda$ của Chương 8 và được sinh bởi các tổng có dấu của các tabloid, mỗi tổng ứng với một cách điền biểu đồ. Một định lý môđun con của James chứng tỏ rằng $S^\lambda$ bất khả quy với đặc trưng $\chi^\lambda$. Các cách điền có hàng và cột tăng dần cho một cơ sở của $S^\lambda$, nên $\chi^\lambda(1) = f^\lambda$. Từ đó có ba quy tắc: quy tắc rẽ nhánh cho phép thu hẹp xuống $S_{n-1}$, quy tắc Young cho các thành phần của $\xi^\mu$, và quy tắc Murnaghan-Nakayama cho các giá trị của $\chi^\lambda$. Công thức độ dài móc tính $f^\lambda$ như một thương của các tích. Một gói Go liệt kê các bảng, tính các đặc trưng và viết ra các ma trận của $S^\lambda$.

## Mục tiêu

Sau chương này, bạn có thể:

- làm việc với các bảng Young, các bảng chuẩn, cùng nhóm hàng và nhóm cột của chúng;
- dựng môđun Specht $S^\lambda$ từ các polytabloid và chứng minh rằng nó bất khả quy với đặc trưng $\chi^\lambda$;
- duỗi thẳng một polytabloid bằng các hệ thức Garnir và viết nó theo cơ sở gồm các polytabloid chuẩn;
- thu hẹp $\chi^\lambda$ xuống $S_{n-1}$ bằng quy tắc rẽ nhánh, và phân tích $\xi^\mu$ bằng quy tắc Young với các số Kostka;
- tính $f^\lambda$ bằng công thức độ dài móc, và tính các giá trị đặc trưng bằng quy tắc Murnaghan-Nakayama.

## Kiến thức cần có

Từ Chương 8, bạn cần các tabloid và các môđun $M^\lambda$ (@def:symr-tabloid, @def:symr-permutation-module) và thứ tự trội (@def:symr-dominance). Bạn cũng cần bổ đề về hàng và cột (@lem:symr-row-column), các đặc trưng $\chi^\lambda$ (@thm:symr-irreducibles), dạng tam giác của $\xi^\lambda$ (@prop:symr-triangular) và dàn Young (@sec:symr-lattice). Từ Chương 2, bạn cần định lý Maschke (@thm:msk-maschke) và các phần bù trực giao (@cor:msk-unitary-complement), và từ Chương 5, bạn cần luật thuận nghịch Frobenius (@thm:indr-frobenius-reciprocity).
