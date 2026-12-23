---
title: "Ghi chú"
source: content/T5-local-fields/05-extensions/notes.md
source_hash: "b510401b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1906, Dumas dùng đa giác của một đa thức ứng với một số nguyên tố $p$ để chứng minh tính bất khả quy của các đa thức [@dumas1906]. Tên gọi này nhắc đến Newton, người đã dùng một hình vẽ như vậy để giải $g(x, y) = 0$ bằng chuỗi. Năm 1928, Ore bổ sung các đa thức thặng dư và dùng chúng để tìm các iđêan nguyên tố nằm trên $p$ trong một trường số [@ore1928]. Phương pháp của Guàrdia, Montes và Nart hoàn thiện công trình này bằng các đa giác bậc cao hơn [@guardia2012].

Năm 1913, Kürschák định nghĩa giá trị tuyệt đối trên các trường tùy ý và xây dựng bổ sung đầy đủ [@kurschak1913]. Cùng năm đó, Ostrowski trả lời một số câu hỏi của bài báo này [@ostrowski1913]. Bài báo dài của ông năm 1935 trình bày lý thuyết tổng quát cho mọi định giá, cùng với độ khuyết [@ostrowski1935]. Bổ đề trong @sec:lext-krasner mang tên Krasner, người đã nghiên cứu các mở rộng của một trường đầy đủ trong một loạt bài bắt đầu từ năm 1946 [@krasner1946].

## Đi tiếp từ đây

Chương 6 tách một mở rộng thành một phần không phân nhánh với $e = 1$ và một phần phân nhánh hoàn toàn với $f = 1$. Chương đó dùng bổ đề Krasner để chứng tỏ rằng một trường địa phương có đặc số $0$ chỉ có hữu hạn mở rộng với mỗi bậc. Chương 7 nghiên cứu nhóm $\operatorname{Gal}(L_w/K_v)$ cùng với lọc của nó, và Chương 8 tính iđêan sai phân và biệt thức từ cơ sở trong @thm:lext-ef. Trong Chương 12, một dạng toàn phương trên $\mathbb{Q}$ được nghiên cứu trên mọi bổ sung đầy đủ của $\mathbb{Q}$.

Trường $\mathbb{C}_p$ cùng với tác động của nhóm Galois của $\mathbb{Q}_p$ là điểm xuất phát của lý thuyết Hodge $p$-adic. T14 bắt đầu từ đó.

## Sách khác

[@neukirch1999, Chương II, Các mục 4, 6, 8 và 9] trình bày việc thác triển các giá trị tuyệt đối, đa giác Newton và lý thuyết Galois của các chỗ. [@serre1979, Chương II] trình bày các trường đầy đủ với một định giá rời rạc bằng các môđun. [@cassels1986, Các chương 6 đến 9] có nhiều phép tính với các đa giác và với các nhân tử trên $\mathbb{Q}_p$. [@koblitz1984, Các chương III và IV] xây dựng $\mathbb{C}_p$ và dùng đa giác Newton cho các chuỗi lũy thừa.

Mathlib có thác triển của giá trị tuyệt đối dưới tên gọi chuẩn phổ (spectral norm), bổ đề Krasner, và trường $\mathbb{C}_p$ cùng với chứng minh rằng nó đóng đại số [@mathlib2026]. Đa giác Newton của một đa thức trên một trường có giá trị tuyệt đối là một việc còn để ngỏ cho phần Lean của bộ sách này.
