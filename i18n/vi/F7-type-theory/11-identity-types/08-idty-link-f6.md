---
title: 'Liên kết: tương đương phạm trù'
source: content/F7-type-theory/11-identity-types/08-idty-link-f6.md
source_hash: "81c7e2cd"
translator: agent
reviewed_by: ""
---

Mục này gặp F6. Nó đọc mô hình grupoit và tiên đề đơn trị bằng ngôn ngữ phạm trù, và phát biểu dạng mà tính đơn trị có đối với các phạm trù. Các chương sau không phụ thuộc vào nó.

## Các phạm trù tương đương {#sec:idty-f6-link link=F6}

Mô hình grupoit của Mục 11.4 diễn giải một kiểu như một [[groupoid|grupoit]], một phạm trù trong đó mọi cấu xạ đều là đẳng cấu. Vũ trụ của nó gần $\mathrm{Bool}$ là grupoit của các tập hợp có hai phần tử và các song ánh. F6 đã cho một [[equivalence-of-categories|tương đương phạm trù]] giữa grupoit này và phạm trù có một vật mà các cấu xạ là hai hoán vị của hai phần tử (@def:eqv-equivalence, @ex:eqv-bijections). Một tương đương bảo toàn các vật sai khác đẳng cấu và bảo toàn chính xác các cấu xạ, nên hai vòng tại $\mathrm{Bool}$ trong @fig:idty-groupoid-model chính là hai hoán vị.

Trong lý thuyết tập hợp, các phạm trù tương đương hiếm khi bằng nhau, và một khẳng định về các phạm trù mà thay đổi qua tương đương bị coi là phát biểu không đúng cách. Các nền tảng đơn trị biến thói quen này thành một định lý. Một phạm trù trong lý thuyết kiểu đồng luân có một kiểu các vật và một tập các cấu xạ giữa hai vật bất kỳ. Nó là đơn trị khi, với hai vật bất kỳ $a$ và $b$, ánh xạ từ $\mathrm{Id}(a, b)$ tới các đẳng cấu từ $a$ tới $b$, định nghĩa bằng quy nạp đường giống như $\mathrm{idtoeqv}$, là một tương đương. Ahrens, Kapulkin và Shulman đã chứng minh rằng với các phạm trù đơn trị $\mathcal{C}$ và $\mathcal{D}$, ánh xạ từ $\mathrm{Id}(\mathcal{C}, \mathcal{D})$ tới các tương đương phạm trù từ $\mathcal{C}$ tới $\mathcal{D}$ là một tương đương của các kiểu [@ahrens2015; @hottbook2013, Chapter 9]. Vậy các phạm trù đơn trị tương đương thì bằng nhau, và mọi phép dựng trên các phạm trù đều tôn trọng tương đương, nhờ phép vận chuyển. Cũng bài báo đó cho mỗi phạm trù một đầy đủ hóa đơn trị, gọi là đầy đủ hóa Rezk của nó, cùng một hàm tử tới nó đầy đủ và trung thành và toàn ánh trên các vật sai khác đẳng cấu.
