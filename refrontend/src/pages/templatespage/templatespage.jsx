import { Link, useParams } from "react-router-dom";
import { templates } from "../home/templateImports";

const TemplatePage = () => {
  const { id } = useParams();
  const template = templates.find((item) => String(item.id) === id);

  return (
    <main className="max-w-3xl mx-auto px-4 pt-28 pb-12 text-center">
      <h1 className="text-2xl font-bold text-[#536E96]">
        {template ? template.name : "Template not found"}
      </h1>
      {template && (
        <img
          src={template.imageUrl}
          alt={`Preview of ${template.name}`}
          className="mx-auto my-8 border"
        />
      )}
      <Link to="/" className="text-blue-600 hover:underline">
        Back to home
      </Link>
    </main>
  );
};

export default TemplatePage;
