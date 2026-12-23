---
title: "Bổ sung đầy đủ"
source: content/T5-local-fields/02-completions/index.md
source_hash: "a5ae68e3"
translator: agent
reviewed_by: ""
---

Ta tìm một chuỗi lũy thừa $y = a_0 + a_1t + a_2t^2 + \cdots$ có các hệ số trong $\mathbb{F}_7$ và thỏa mãn $y^2 = 1 + t$. Với $a_0 = 1$, có đúng một chuỗi như vậy, và nó bắt đầu bằng $1 + 4t + 6t^2 + 4t^3$. Bây giờ ta thay $t$ bằng số nguyên tố 7 và tìm một căn bậc hai của $1 + 7 = 8$ trong $\mathbb{Q}_7$. Với chữ số đầu tiên là 1, lại có đúng một căn, và các chữ số của nó là $1, 4, 2, 1, \ldots$ Hai chữ số đầu trùng với các hệ số của chuỗi, còn chữ số thứ ba thì không. @fig:lcmp-opening kiểm tra cả hai căn bằng phép nhân.

::: figure fig:lcmp-opening {fig=t5-lcmp-opening width=0.95}
Bình phương của hai căn, tính từ bốn chữ số $a_n$. Các số $c_n$ là tổng của các tích $a_ia_j$ với $i + j = n$. (a) Trong $\mathbb{Q}_7$, các tổng này có số nhớ, và số nhớ chuyển sang phải một vị trí. (b) Trong $\mathbb{F}_7[[t]]$, mỗi tổng được rút gọn modulo 7 và không có gì phải nhớ.
:::

Cả hai căn đến từ cùng một phép tính. Ở mỗi bước, một phương trình đồng dư tuyến tính modulo 7 cho chữ số tiếp theo. Hai phép tính chỉ khác nhau ở một điểm: trong $\mathbb{Q}_7$ các chữ số có số nhớ, còn trong trường các chuỗi thì không.

Chương này cho thấy hai trường đó giống nhau đến mức nào. Mỗi trường là bổ sung đầy đủ của một trường nhỏ, $\mathbb{Q}$ hoặc $\mathbb{F}_7(t)$. Mỗi phần tử là một chuỗi theo các lũy thừa của một phần tử cố định, với các chữ số lấy từ một tập hữu hạn. Một chuỗi hội tụ ngay khi các số hạng của nó tiến tới 0. Hơn nữa, vành các số nguyên là compact, nên việc tìm lần lượt vô hạn chữ số luôn dẫn tới một giới hạn. Các trường có những tính chất này là các trường địa phương, và phần còn lại của cuốn sách nói về chúng.

## Mục tiêu

Sau chương này bạn có thể:

- nói những gì giữ nguyên khi một trường được bổ sung đầy đủ, và tìm các bổ sung đầy đủ của $\mathbb{Q}$, của $\mathbb{F}_q(t)$ và của các mở rộng hữu hạn của chúng;
- xác định một chuỗi có hội tụ hay không trong một trường đầy đủ với giá trị tuyệt đối phi Archimedes, và đổi thứ tự các số hạng của nó;
- viết một phần tử thành một chuỗi theo một phần tử đơn trị hóa, với một tập chữ số bất kỳ, và tính một nghịch đảo tới một số chữ số cho trước;
- tìm hàm hữu tỉ ứng với một dãy hệ số tuần hoàn;
- chứng minh một trường là compact địa phương, hoặc không phải như vậy;
- tách nhóm nhân của một trường địa phương thành các lũy thừa của một phần tử đơn trị hóa và các phần tử khả nghịch.

## Kiến thức cần có

Từ Chương 1, bạn cần [[place-of-field|các chỗ của một trường]], các đĩa, các định giá và các chỗ của $k(t)$: @prop:labs-discs, @prop:labs-same-ring và @thm:labs-rational-places. Từ T2, bạn cần Chương 11 tới hết Mục 11.5: bổ sung đầy đủ của một trường, [[p-adic-integers|các số nguyên $p$-adic]] và bổ đề Hensel cho một nghiệm. Một nhận xét trong @sec:lcmp-laurent còn dùng Mục 11.9. Từ A7, bạn cần [[discrete-valuation-ring|các vành định giá rời rạc]] của Chương 10 và [[adic-completion|đầy đủ hóa $I$-adic]] của Chương 8. Từ G1, bạn cần các không gian [[locally-compact|compact địa phương]] (Chương 5) và [[topological-group|các nhóm tôpô]].

Trong chương này, $K$ là một [[valued-field|trường có giá trị tuyệt đối]], tức là một trường cùng với một [[absolute-value-on-field|giá trị tuyệt đối]] $\lvert x \rvert$. Nếu giá trị tuyệt đối này là phi Archimedes thì $\mathcal{O}_K$ là vành các phần tử $x$ có $\lvert x \rvert \leq 1$, $\mathfrak{m}_K$ là iđêan tối đại của vành đó, tức là tập các $x$ có $\lvert x \rvert < 1$, và $k = \mathcal{O}_K/\mathfrak{m}_K$ là [[residue-field-valued|trường thặng dư]]. Ta viết $\lvert K^\times \rvert$ cho nhóm các giá trị $\lvert x \rvert$ với $x \neq 0$, một nhóm con của nhóm các số thực dương. Trường $K$ có *định giá rời rạc* nếu $\lvert K^\times \rvert$ được sinh bởi một số nhỏ hơn 1. Một phần tử $\pi$ có giá trị tuyệt đối bằng số đó là một [[uniformizer|phần tử đơn trị hóa]], và $v_K(x) = n$ có nghĩa là $\lvert x \rvert = \lvert \pi \rvert^n$. Ta đặt $v_K(0) = \infty$.
