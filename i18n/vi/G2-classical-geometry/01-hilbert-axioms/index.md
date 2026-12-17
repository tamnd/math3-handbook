---
title: Các tiên đề từ Euclid đến Hilbert
source: content/G2-classical-geometry/01-hilbert-axioms/index.md
source_hash: "ca80f637"
translator: agent
reviewed_by: ""
---

Mệnh đề đầu tiên trong bộ Cơ sở của Euclid dựng một tam giác đều trên một đoạn thẳng $AB$. Vẽ đường tròn tâm $A$ đi qua $B$ và đường tròn tâm $B$ đi qua $A$, và gọi giao điểm của chúng là $C$, như trong @fig:hax-opening. Khi đó $AC$ và $BC$ đều bằng $AB$. Chứng minh dùng một điểm mà không định đề nào của Euclid cung cấp: không có gì trong danh sách của ông nói rằng hai đường tròn gặp nhau.

::: figure fig:hax-opening {fig=g2-hax-opening width=0.62}
Mệnh đề I.1 của Euclid. Hai đường tròn tâm $A$ và tâm $B$, mỗi đường đi qua tâm của đường kia, cắt nhau tại $C$, và tam giác $ABC$ là tam giác đều. Trong mặt phẳng các điểm có tọa độ hữu tỉ, với $A = (0, 0)$ và $B = (1, 0)$, điểm $C = (1/2, \sqrt{3}/2)$ không có mặt, nên hai đường tròn không gặp nhau. Chấm rỗng đánh dấu điểm này.
:::

Chương này sửa lại nền móng. Nó đọc các định đề của Euclid, tìm ra những gì chúng bỏ sót, và thay chúng bằng các tiên đề của David Hilbert. Hilbert có năm nhóm tiên đề. Ở đây ta dùng bốn nhóm: liên thuộc, thứ tự, bằng nhau và song song. Nhóm thứ năm, liên tục, xuất hiện trong @sec:hax-cartesian. Sau mỗi nhóm, ta hỏi những phát biểu nào suy ra từ các tiên đề đã có, và ta trả lời bằng các mô hình. Một mô hình là một cấu trúc trong đó các tiên đề đúng. Một mô hình hữu hạn có bảy điểm cho thấy các tiên đề liên thuộc không nói gì về đường song song. Mặt phẳng với khoảng cách taxi cho thấy trường hợp bằng nhau c.g.c không suy ra từ các tiên đề khác.

Phần giữa của chương là hình học trung tính, hình học của các tiên đề Hilbert không có tiên đề song song. Trong đó ta chứng minh rằng tổng các góc của một tam giác nhiều nhất là $180^\circ$, và rằng dạng Playfair của tiên đề song song đúng khi và chỉ khi tổng các góc là $180^\circ$. Đĩa và mặt cầu của các chương sau cho các trường hợp còn lại. Chương kết thúc với các mặt phẳng afin hữu hạn, vốn thỏa mãn các tiên đề liên thuộc và tiên đề song song, và với một chương trình kiểm tra các tiên đề cho một danh sách hữu hạn các đường thẳng.

## Mục tiêu

Sau chương này, bạn có thể:

- chỉ ra chỗ các chứng minh của Euclid dùng những sự kiện mà các định đề của ông không phát biểu;
- phát biểu các tiên đề liên thuộc, thứ tự và bằng nhau của Hilbert, và quyết định một cấu trúc cho trước có thỏa mãn chúng hay không;
- chứng minh một phát biểu độc lập với một tập tiên đề bằng hai mô hình;
- chứng minh định lý phân chia mặt phẳng và định lý thanh ngang, và các trường hợp bằng nhau g.c.g và c.c.c từ c.g.c;
- chứng minh định lý Saccheri-Legendre, và chứng minh rằng tiên đề Playfair tương đương với tổng các góc bằng $180^\circ$;
- chứng tỏ rằng $\mathbb{R}^2$ là một mô hình của các tiên đề Hilbert, và rằng c.g.c không đúng với khoảng cách taxi;
- dựng mặt phẳng afin trên một trường hữu hạn, và đếm các điểm và các đường thẳng của một mặt phẳng afin hữu hạn.

## Kiến thức cần có

Từ hình học phổ thông, bạn cần tam giác, góc tính bằng độ và các trường hợp bằng nhau, như trong bài kiểm tra @sec:g2-are-you-ready. Từ A1, bạn cần tích vô hướng và định lý côsin cho vectơ, cho @sec:hax-cartesian. Từ A3 hoặc A1, bạn cần trường hữu hạn: các số nguyên modulo một số nguyên tố $p$ tạo thành một trường $\mathbb{F}_p$, như trong câu 9 của bài kiểm tra. Ta dùng một [[field|trường]] có bốn phần tử trong @sec:hax-finite-models, và ta dựng nó ở đó.
