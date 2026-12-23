---
title: "Mở rộng không phân nhánh và phân nhánh hoàn toàn"
source: content/T5-local-fields/06-unramified-ramified/index.md
source_hash: "16f7bc9c"
translator: agent
reviewed_by: ""
---

Trường $\mathbb{Q}_2$ có bao nhiêu mở rộng bậc hai? Các lớp bình phương trả lời câu hỏi này: có tám lớp (@ex:lcdv-square-classes-two), và mỗi lớp trừ lớp của $1$ cho một trường. @fig:lunr-opening cho thấy bảy trường này. Một trong số chúng khác với các trường còn lại.

::: figure fig:lunr-opening {fig=t5-lunr-opening width=0.95}
Bảy mở rộng bậc hai $\mathbb{Q}_2(\sqrt d)$ của $\mathbb{Q}_2$. Khi $d = 5$, trường thặng dư lớn lên từ $\mathbb{F}_2$ thành $\mathbb{F}_4$, với $e = 1$ và $f = 2$. Với sáu giá trị $d$ còn lại, một mức mới $\frac12$ xuất hiện, với $e = 2$ và $f = 1$. Số bên dưới mỗi trường là định giá của biệt thức của đa thức tối tiểu của một phần tử sinh của vành các số nguyên.
:::

Một mở rộng có thể lớn lên theo hai hướng: ở trường thặng dư, hoặc ở nhóm giá trị. Chương này nghiên cứu hai trường hợp thuần túy. Nếu chỉ trường thặng dư lớn lên thì mở rộng là một bản sao của một mở rộng của các trường thặng dư. Ngoài ra không còn gì phải biết về nó. Nếu chỉ nhóm giá trị lớn lên thì mở rộng được sinh bởi một nghiệm của một đa thức Eisenstein.

Mỗi mở rộng hữu hạn của một trường địa phương được tạo thành từ hai bước này. Do đó ta có thể liệt kê mọi mở rộng có bậc nhỏ. Ở cuối chương, ta tính toán với chúng.

## Mục tiêu

Sau chương này bạn có thể:

- mô tả mọi mở rộng không phân nhánh của một trường địa phương bằng các căn của đơn vị, cùng với tác động của tự đẳng cấu Frobenius;
- tách một mở rộng hữu hạn thành một bước không phân nhánh và một bước phân nhánh hoàn toàn;
- tìm một phần tử đơn trị hóa và vành các số nguyên nhờ một đa thức Eisenstein;
- viết một mở rộng phân nhánh hiền nhờ một căn của một phần tử đơn trị hóa, và tính nhóm Galois của nó;
- giải thích vì sao một trường địa phương có đặc số $0$ chỉ có hữu hạn mở rộng với mỗi bậc, và liệt kê chúng trong các trường hợp nhỏ;
- tìm $e$, $f$ và vành các số nguyên của các trường sinh bởi các căn của đơn vị trên $\mathbb{Q}_p$.

## Kiến thức cần có

Từ Chương 3, bạn cần các dạng của bổ đề Hensel (@thm:lhen-factorization, @prop:lhen-newton, @prop:lhen-powers) và các căn của đơn vị (@prop:lhen-roots-of-unity). Từ Chương 4, bạn cần lọc của nhóm các phần tử khả nghịch (@prop:lcdv-filtration) và các lớp bình phương (@cor:lcdv-square-classes). Từ Chương 5, bạn cần công thức $n = ef$ cùng với cơ sở của nó (@thm:lext-ef), đa giác Newton (@thm:lext-newton-polygon) và các đa thức gần nhau (@prop:lext-near-polynomials). Từ A5, bạn cần các trường hữu hạn và lý thuyết Galois.

Trong chương này, $K$ là một trường đầy đủ với một định giá rời rạc $v_K$, vành định giá $\mathcal{O}_K$, một phần tử đơn trị hóa $\pi$ và trường thặng dư $k$. Ta cố định một bao đóng đại số $\bar K$ với giá trị tuyệt đối của @cor:lext-conjugates. Nếu không nói gì khác, mọi mở rộng đại số của $K$ đều là trường con của $\bar K$. Ta ký hiệu $v$ là thác triển của $v_K$ lên $\bar K$. Do đó $v(\pi) = 1$, và một phần tử đơn trị hóa $\Pi$ của một mở rộng hữu hạn $L$ có $v(\Pi) = \frac1e$. Trường thặng dư của $L$ là $\ell$.
