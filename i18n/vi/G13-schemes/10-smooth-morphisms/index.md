---
title: "Vi phân và cấu xạ trơn"
source: content/G13-schemes/10-smooth-morphisms/index.md
source_hash: "d3a1df4c"
translator: agent
reviewed_by: ""
---

Đồ thị của $f = x^3 + 2x + 1$ trên $\mathbb{F}_5$ có năm điểm (@fig:smo-opening). Nó có một tiếp tuyến tại điểm $(2, 3)$ không? Trên một trường hữu hạn không có giới hạn, và cũng không có số nhỏ. Nhưng đường thẳng $y = 4x$ đi qua $(2, 3)$, và $f - 4x = (x - 2)^2(x - 1)$. Vậy đường thẳng gặp đồ thị hai lần tại $(2, 3)$, và một lần nữa tại $(1, 4)$. Không có đường thẳng nào khác qua $(2, 3)$ có một không điểm kép ở đó.

::: figure fig:smo-opening {fig=g13-smo-opening width=0.7}
Đồ thị của $x^3 + 2x + 1$ trên $\mathbb{F}_5$ và tiếp tuyến $y = 4x$ của nó tại $(2, 3)$. Chương trình tìm hệ số góc $4$ bằng một số $\varepsilon$ có bình phương là $0$. Đường thẳng gặp lại đồ thị tại $(1, 4)$.
:::

Đạo hàm của một đa thức là một quy tắc của đại số. Chương này cho quy tắc đó một chỗ ở: một môđun $\Omega_{B/A}$ cho mỗi đồng cấu vành $A \to B$, và một bó tựa mạch lạc $\Omega_{X/S}$ cho mỗi cấu xạ của các lược đồ. Hạng của các thớ thặng dư của bó này cho bạn biết ở đâu một cấu xạ giống như phép chiếu của một tích. Một cấu xạ như vậy là *trơn*.

Một đường cong với các hệ số nguyên cho một đường cong trên $\mathbb{F}_p$ với mỗi số nguyên tố $p$. Với những $p$ nào thì đường cong trên $\mathbb{F}_p$ có một điểm kỳ dị? Ở cuối chương, bạn có thể trả lời câu hỏi này cho một đường cong, và một chương trình trả lời nó cho nhiều đường cong.

## Mục tiêu

Sau chương này, bạn có thể:

- tính môđun các vi phân của một đại số từ các phương trình của nó;
- dùng hai dãy khớp của các vi phân, và tìm những nơi chúng không khớp ở bên trái;
- quyết định xem một cấu xạ có trơn, étale hay không phân nhánh hay không, và tìm số chiều tương đối của nó;
- so sánh các lược đồ trơn trên một trường với các lược đồ chính quy, kể cả trên một trường không hoàn chỉnh;
- nâng các điểm của một lược đồ trơn theo từng bước, và từ đó thu được bổ đề Hensel;
- tính bó chính tắc của không gian xạ ảnh và của một siêu mặt trơn;
- tìm các số nguyên tố mà tại đó một đường cong phẳng trên $\mathbb{Z}$ trở thành kỳ dị.

## Kiến thức cần có

Bạn cần các Chương 1 đến 5 và Chương 8 của cuốn sách này, cùng với đường chéo từ Chương 6. Ba thứ xuất hiện nhiều nhất là các số đối ngẫu (@def:aff-thickening), các cấu xạ trình bày hữu hạn địa phương (@def:mph-finite-type) và các thớ thặng dư của một bó tựa mạch lạc (@prop:qcoh-nakayama). Từ A7, chương dùng các vành địa phương chính quy (Chương 11) và các vành địa phương đầy đủ (Chương 8). Từ A6, chương dùng các dãy khớp chẻ ra (Chương 3) và các lũy thừa ngoài (Chương 8). Từ A5, chương dùng các mở rộng tách được (Chương 4). Từ G7, chương dùng các cơ sở siêu việt tách được (Chương 4), và so sánh các khái niệm mới với các điểm trơn (Chương 5) và các ước chính tắc (Chương 8). Chỉ Mục 10.10 nhắc đến các ước của Chương 9, để nối hai cách ký hiệu.
