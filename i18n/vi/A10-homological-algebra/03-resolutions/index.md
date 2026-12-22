---
title: "Giải thức xạ ảnh và nội xạ"
source: content/A10-homological-algebra/03-resolutions/index.md
source_hash: "295575a0"
translator: agent
reviewed_by: ""
---

Hãy mô tả nhóm $\mathbb{Z}/2$ bằng các môđun tự do: chọn các phần tử sinh, rồi các phần tử sinh của các quan hệ giữa chúng, rồi các phần tử sinh của các quan hệ giữa những quan hệ đó, và cứ thế. Trên vành $\mathbb{Z}$ việc này kết thúc sau một bước. Trên vành $\mathbb{Z}/4$ nó không bao giờ kết thúc, và trên vành nhóm của một nhóm có hai phần tử nó cũng không bao giờ kết thúc. @fig:resl-three-rings cho thấy ba mô tả này. Mỗi bước đều có những lựa chọn. Phần nào của kết quả không phụ thuộc vào các lựa chọn?

::: figure fig:resl-three-rings {fig=a10-resl-three-rings width=0.95}
Môđun $\mathbb{Z}/2$ trên ba vành. Mỗi hàng là khớp, và mọi số hạng đứng trước $\mathbb{Z}/2$ đều tự do. Các con số là các hạng. Hai hàng cuối không bao giờ kết thúc ở bên trái, với $R = \mathbb{Z}[C_2]$.
:::

Chương này thay một vật của một phạm trù abel bằng một phức các vật xạ ảnh ở bên trái, hay các vật nội xạ ở bên phải. Định lý chính nói rằng phức đó là duy nhất sai khác đồng luân. Vậy mỗi hàm tử cộng tính cho một câu trả lời phụ thuộc vào vật chứ không phụ thuộc vào các lựa chọn, và Chương 4 dựng các hàm tử dẫn xuất trên sự kiện này.

## Mục tiêu

Sau chương này, bạn có thể:

- viết các giải thức của một môđun và của một bó;
- nâng một cấu xạ lên các giải thức, và tìm một đồng luân giữa hai cấu xạ nâng;
- lấy giải thức của số hạng giữa của một dãy khớp ngắn từ các giải thức của hai đầu;
- chứng minh từ một phép liên hợp rằng một phạm trù có đủ vật nội xạ;
- thay một phức bị chặn dưới bằng một phức các vật nội xạ;
- tính chiều xạ ảnh của một môđun từ một giải thức;
- tìm bao nội xạ và giải thức nội xạ tối tiểu của một môđun.

## Kiến thức cần có

Từ Chương 1 bạn cần các [[homotopy-of-complexes|đồng luân]] (@def:chcx-homotopy), các [[quasi-isomorphism|tựa đẳng cấu]] và phép săn bằng phủ (@prop:chcx-covers), và từ Chương 2 là dãy khớp dài và nón. A6 có các [[projective-module|môđun xạ ảnh]] và [[injective-module|môđun nội xạ]] (@def:proj-projective, @def:injf-injective), các [[projective-resolution|giải thức]] đầu tiên (@def:proj-resolution) và tiêu chuẩn Baer (@thm:injf-baer). F6 có các [[abelian-category|phạm trù abel]], các hàm tử liên hợp, và các [[sheaf|bó]] với các [[stalk|thớ]] của chúng (@def:shv-sheaf, @def:shv-stalk).
