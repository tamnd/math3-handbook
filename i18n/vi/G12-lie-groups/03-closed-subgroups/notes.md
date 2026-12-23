---
title: "Ghi chú"
source: content/G12-lie-groups/03-closed-subgroups/notes.md
source_hash: "cee824f6"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1929, von Neumann chứng minh rằng một nhóm đóng gồm các ma trận khả nghịch là một đa tạp giải tích [@vonneumann1929]. Bài tổng quan năm 1930 của Cartan có định lý cho các nhóm con đóng của mọi nhóm Lie [@cartan1930]. Cuốn sách năm 1946 của Chevalley xét các nhóm Lie như các đa tạp một cách toàn cục [@chevalley1946].

Năm 1935, Stiefel nghiên cứu các hệ trường hướng trên các đa tạp [@stiefel1935], và các đa tạp gồm các khung mang tên ông. Cùng năm đó, Hurewicz nghiên cứu các nhóm đồng luân ở mọi số chiều [@hurewicz1935]. Dãy của @thm:gsub-exact-sequence là phần cuối của một dãy dài hơn cho các nhóm này. Steenrod viết cuốn sách đầu tiên về các phân thớ [@steenrod1951].

Montgomery và Samelson nghiên cứu các nhóm tác động bắc cầu lên các mặt cầu [@montgomerysamelson1943]. Bài toán của @exr:gsub-sphere-groups đến từ đó. Higham làm cho phép lặp Newton tính nhân tử cực trở nên nhanh, bằng một phép co giãn các ma trận, và nghiên cứu tính ổn định của nó [@higham1986].

## Một định lý mà ta không chứng minh

Một nhóm con của một nhóm Lie là một nhóm con Lie nếu nó liên thông bởi các cung chỉ cần liên tục. Yamabe chứng minh điều đó trong một bài báo ngắn hai trang [@yamabe1950]. @exr:gsub-arcwise là trường hợp các cung trơn.

## Sách khác

[@lee2013, Chapters 7, 20 and 21] xét các nhóm con đóng, các thương và các quỹ đạo. [@broeckertomdieck1985, Chapter I] có các không gian thuần nhất của các nhóm compact. [@hall2015] chứng minh định lý nhóm con đóng cho các nhóm ma trận, và [@knapp2023] đi xa hơn chương này nhiều.

Mathlib có `Subgroup.isOpen_of_mem_nhds` cho các nhóm con mở, và `QuotientGroup.instIsTopologicalGroup` cho nhóm tôpô $G/N$ [@mathlib2026].
