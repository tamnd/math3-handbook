---
title: "Chương trình làm bằng chứng"
source: content/F10-topos-theory/11-effective-topos/01-eftp-opening.md
source_hash: "cb058140"
translator: agent
reviewed_by: ""
---

Năm 1945 Kleene cho các câu số học một nghĩa mới [@kleene1945]. Một số $e$ *hiện thực hóa* một câu nếu $e$ mã hóa một bằng chứng cho câu đó, theo các quy tắc sau. Một số bất kỳ hiện thực hóa một đẳng thức đúng giữa các hạng thức đóng. Một số hiện thực hóa $\phi \wedge \psi$ nếu nó mã hóa một cặp gồm một phần tử hiện thực hóa (realizer) của $\phi$ và một phần tử hiện thực hóa của $\psi$. Nó hiện thực hóa $\phi \vee \psi$ nếu nó mã hóa một nhãn chỉ ra một vế và một phần tử hiện thực hóa của vế đó. Nó hiện thực hóa $\phi \Rightarrow \psi$ nếu nó là mã của một chương trình gửi mỗi phần tử hiện thực hóa của $\phi$ đến một phần tử hiện thực hóa của $\psi$. Nó hiện thực hóa $\exists n \, \phi(n)$ nếu nó mã hóa một số $m$ và một phần tử hiện thực hóa của $\phi(m)$. Nó hiện thực hóa $\forall n \, \phi(n)$ nếu nó là mã của một chương trình gửi mỗi $n$ đến một phần tử hiện thực hóa của $\phi(n)$.

## Các quy tắc thay đổi điều gì

Các quy tắc này đi theo cách đọc không hình thức của logic trực giác, theo đó một chứng minh của $\phi \Rightarrow \psi$ là một phương pháp biến các chứng minh của $\phi$ thành các chứng minh của $\psi$. Các quy tắc làm cho từ “phương pháp” trở nên chính xác: một phương pháp là một chương trình.

Các quy tắc cho $\vee$ và $\forall$ đòi hỏi nhiều. Một phần tử hiện thực hóa của $\forall n \, (\phi(n) \vee \neg \phi(n))$ là một chương trình quyết định $\phi$. Vậy với một vị từ mà không chương trình nào quyết định được, chẳng hạn bài toán dừng, luật bài trung không có phần tử hiện thực hóa nào. Không có trường hợp riêng nào của luật bài trung bị bác bỏ: với mỗi $n$, một trong hai câu $\phi(n)$ và $\neg\phi(n)$ có một phần tử hiện thực hóa. Nhưng $\neg \forall n \, (\phi(n) \vee \neg \phi(n))$ có một phần tử hiện thực hóa. Điểm mấu chốt là cùng một chương trình phải dùng được cho mọi $n$ cùng một lúc. Ta gọi điều này là *tính đều*, và nó là nguồn gốc của mọi điều trong chương này.

## Từ các phần tử hiện thực hóa đến một topos

Hyland tìm ra một topos có logic nội tại là tính hiện thực hóa được của Kleene [@hyland1982]. Ông gọi nó là *topos hữu hiệu*. Các vật của nó là các tập có một quan hệ bằng nhau với các phần tử hiện thực hóa, và các ánh xạ của nó là các quan hệ có các phần tử hiện thực hóa. Phép dựng chỉ cần một đại số của các chương trình: một tập có một phép áp dụng bộ phận và hai hằng $\mathsf{k}$ và $\mathsf{s}$. Vì vậy ta dựng một topos $\mathsf{RT}(\mathbb{A})$ cho mỗi đại số $\mathbb{A}$ như vậy, và topos hữu hiệu là trường hợp của các mã chương trình của Kleene.

Topos này khác các topos của các chương trước. Nó không phải là một topos Boole. Các bó đối với phủ định kép của nó chính là các tập hợp, nên nó chứa một bản sao của $\mathsf{Set}$ làm một topos con. Nó có một vật số tự nhiên, nhưng nó không có các tổng của $\mathsf{Set}$, nên nó không phải là một topos Grothendieck. Số học của nó là tính hiện thực hóa được năm 1945 của Kleene.

::: check chk:eftp-opening
Những số nào hiện thực hóa câu $2 + 2 = 4$, và những số nào hiện thực hóa câu $2 + 2 = 5$? Hãy mô tả một phần tử hiện thực hóa của $\exists n \, (n + n = 6)$ theo các mã của các cặp.
:::
