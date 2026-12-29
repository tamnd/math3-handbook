---
title: "Lý thuyết hình học và topos phân loại"
source: content/F10-topos-theory/10-classifying-toposes/index.md
source_hash: "498a6aaf"
translator: agent
reviewed_by: ""
---

Một nhóm trong một topos là một vật cùng ba ánh xạ thỏa mãn một số phương trình. Một vành địa phương là một vành có thêm hai tiên đề, và một nhóm xoắn có một tiên đề với một phép “hoặc” vô hạn. Với mỗi lý thuyết $\mathbb{T}$ như vậy có một topos Grothendieck $\mathsf{Set}[\mathbb{T}]$ có tính chất sau: các mô hình của $\mathbb{T}$ trong một topos Grothendieck $\mathcal{E}$ bất kỳ là các cấu xạ hình học $\mathcal{E} \to \mathsf{Set}[\mathbb{T}]$. Chương này dựng $\mathsf{Set}[\mathbb{T}]$ từ cú pháp của $\mathbb{T}$, và tính nó cho các vật, các lý thuyết đại số, các vành địa phương và các tập quyết định được vô hạn. @fig:clto-opening cho thấy trường hợp đầu tiên.

::: figure fig:clto-opening {fig=f10-clto-opening width=0.9}
Topos phân loại vật tại một điểm. Phía trên: các tập hữu hạn $[0], \dots, [3]$ và ba ánh xạ giữa chúng. Phía dưới: các giá trị của hàm tử $[n] \mapsto \mathsf{FinSet}([n], [3])$, có $3^n$ phần tử, và các ánh xạ mà các mũi tên cảm sinh. Chương trình dựng hàm tử này trên mọi ánh xạ giữa các tập có nhiều nhất 3 phần tử, kiểm tra rằng nó là một hàm tử, và kiểm tra các số đếm $1, 3, 9, 27$.
:::

Mục 10.1 chứng minh rằng các hàm tử từ các tập hữu hạn vào các tập phân loại các vật. Mục 10.2 định nghĩa các công thức hình học, các lý thuyết và các mô hình, và Mục 10.3 cho các quy tắc suy diễn và một dạng chuẩn tắc. Mục 10.4 và Mục 10.5 dựng phạm trù cú pháp và site cú pháp của một lý thuyết. Mục 10.6 chứng minh rằng các bó trên site này tạo thành topos phân loại. Mục 10.7 tính các ví dụ, và Mục 10.8 xét các lý thuyết mạch lạc và các điểm. Mục 10.9 so sánh hai cách trình bày của cùng một topos.

## Mục tiêu

Sau chương này bạn có thể:

- viết một lý thuyết dưới dạng các dãy suy diễn hình học, hoặc chỉ ra rằng các mô hình của nó không phải là các mô hình của một lý thuyết hình học nào;
- suy dẫn các dãy suy diễn trong logic hình học, và đưa một công thức hình học về dạng chuẩn tắc;
- dựng site cú pháp của một lý thuyết và chứng minh rằng các bó trên nó phân loại các mô hình;
- tính topos phân loại của một lý thuyết đại số, của các vành địa phương và của một lý thuyết các mệnh đề;
- chứng minh các định lý đầy đủ từ mô hình generic và từ định lý Deligne;
- đi lại giữa một topos các tác động liên tục và một topos các bó thông qua lý thuyết mà cả hai cùng phân loại.

## Kiến thức cần có

Từ Chương 2 bạn cần các tôpô, các cơ sở, tôpô nguyên tử, các site dưới chính tắc và site Zariski (@def:gtop-topology, @def:gtop-pretopology, @def:gtop-atomic, @ex:gtop-fininj, @thm:gtop-canonical, @def:gtop-zariski). Từ Chương 3 bạn cần các bó con, các lượng từ, các toàn cấu, bổ đề so sánh và các tác động liên tục (@prop:shfs-subsheaves, @prop:shfs-quantifiers, @thm:shfs-epi, @thm:shfs-comparison, @thm:shfs-continuous-g-sets). Từ Chương 5 bạn cần các ảnh và các toàn cấu ổn định (@thm:etop-image, @lem:etop-epi-stable). Từ Chương 6 bạn cần phép diễn giải các công thức, phép thế, các quy tắc suy diễn và tính đúng đắn (@def:intl-interpretation, @prop:intl-substitution, @lem:intl-beck-chevalley, @def:intl-deduction, @thm:intl-soundness). Từ Chương 7 bạn cần các hàm tử phẳng và các hàm tử lọc, các hàm tử liên tục, các điểm và định lý Deligne (@thm:gmor-diaconescu, @thm:gmor-lex-extension, @def:gmor-filtering, @thm:gmor-filtering, @thm:gmor-continuous, @def:gmor-point, @def:gmor-enough-points, @def:gmor-coherent-site, @thm:gmor-deligne). Từ Chương 8 bạn cần tôpô phủ định kép trên một tập sắp thứ tự bộ phận (@ex:lawt-poset-not-not).
