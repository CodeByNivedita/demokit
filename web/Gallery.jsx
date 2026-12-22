// FIXTURE: deliberate accessibility defect for the React rule.
export default function Gallery({ items }) {
  return (
    <ul>
      {items.map((item) => (
        <li key={item.id}>
          {/* BUG (REACT001): no alt attribute. */}
          <img src={item.src} width="120" />
        </li>
      ))}
    </ul>
  );
}
