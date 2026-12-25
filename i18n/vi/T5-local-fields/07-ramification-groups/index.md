---
title: "Các nhóm phân nhánh"
source: content/T5-local-fields/07-ramification-groups/index.md
source_hash: "a8bb794e"
translator: agent
reviewed_by: ""
---

Hai trường $\mathbb{Q}_2(\zeta_8)$ và $\mathbb{Q}_2(\sqrt5, \sqrt3)$ có cùng nhóm Galois trên $\mathbb{Q}_2$. Các trường phân rã của $x^3 - 2$ và $x^3 - 3$ trên $\mathbb{Q}_3$ có cùng nhóm Galois và cùng chỉ số phân nhánh. Tuy vậy các trường này khác nhau, và một bất biến số học phải nhận ra điều đó. Ý tưởng là đo xem mỗi tự đẳng cấu làm các phần tử của trường dịch chuyển bao xa. Từ đó ta được một dãy các nhóm con lồng nhau có đánh số, như trong @fig:lrmg-chain.

::: figure fig:lrmg-chain {fig=t5-lrmg-chain width=0.95}
Dãy các nhóm phân nhánh, cùng với các nhóm thương và các trường. Nhóm thương $G/G_0$ là nhóm Galois của mở rộng thặng dư. Nhóm thương $G_0/G_1$ đẳng cấu với một nhóm con của $\ell^\times$, và mỗi nhóm thương tiếp theo đẳng cấu với một nhóm con của $\ell$. Trường $L^{G_0} = L_0$ là mở rộng không phân nhánh lớn nhất của $K$ trong $L$, và $L^{G_1}$ là mở rộng phân nhánh hiền lớn nhất.
:::

Chương 6 đã tách một mở rộng thành một bước không phân nhánh và một bước phân nhánh hoàn toàn. Chương đó mô tả đầy đủ các mở rộng phân nhánh hiền. Chương này nghiên cứu phần hoang dã, khi đặc số thặng dư $p$ là ước của chỉ số phân nhánh. Ta tìm cấu trúc của dãy nhóm, và từ đó được một hạn chế mạnh đối với các nhóm Galois trên một trường địa phương: chúng đều giải được. Sau đó ta xét dáng điệu của dãy nhóm trong một tháp mở rộng. Nhờ một phép đánh số lại do Herbrand tìm ra, dãy nhóm cũng tương thích với các nhóm thương.

Ở cuối chương, dãy nhóm trả lời một câu hỏi về chuẩn. Với một mở rộng cyclic $L/K$ có bậc nguyên tố $r$, các chuẩn lập thành một nhóm con có chỉ số $r$ trong $K^\times$. Điểm nhảy của dãy nhóm cho biết ở mức nào của các phần tử khả nghịch có thể có phần tử không phải là chuẩn. Đây là bước đầu tiên của lý thuyết trường các lớp, và T6 bắt đầu từ đó.

## Mục tiêu

Sau chương này bạn có thể:

- tính các nhóm phân nhánh và các điểm nhảy của chúng cho một mở rộng Galois của một trường địa phương;
- mô tả các nhóm thương của dãy nhóm, và dùng chúng để loại trừ một số nhóm Galois;
- tính hàm Herbrand, và chuyển đổi giữa cách đánh số dưới và cách đánh số trên;
- tìm các điểm nhảy của một trường con hoặc của một trường hợp thành mà không phải tính lại;
- tìm nhóm chuẩn của một mở rộng cyclic có bậc nguyên tố;
- đọc các điểm nhảy từ đa giác Newton của một đa thức Eisenstein.

## Kiến thức cần có

Từ Chương 3, bạn cần phương pháp Newton để tìm nghiệm (@prop:lhen-newton), và từ Chương 4 là lọc của nhóm các phần tử khả nghịch (@prop:lcdv-filtration) cùng các lớp bình phương của $\mathbb{Q}_2$ (@ex:lcdv-square-classes-two). Từ Chương 5, bạn cần công thức $n = ef$ với cơ sở kèm theo (@thm:lext-ef) và đa giác Newton (@thm:lext-newton-polygon). Từ Chương 6, bạn cần phần không phân nhánh của một mở rộng (@cor:lunr-inertia-field), các đa thức Eisenstein (@thm:lunr-eisenstein) và các trường sinh bởi căn của đơn vị (@thm:lunr-cyclotomic). Từ A5, bạn cần lý thuyết Galois. @cor:lrmg-infinite còn dùng các nhóm Galois vô hạn.

Trong chương này, $K$ là một trường đầy đủ với một định giá rời rạc, và $k$ là trường thặng dư của nó. Với một mở rộng hữu hạn $L/K$, trường thặng dư của $L$ là $\ell$. Định giá $v_L$ được chuẩn hóa: $v_L(\Pi) = 1$ với $\Pi$ là một phần tử đơn trị hóa của $L$.
