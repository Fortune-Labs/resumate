import PropTypes from 'prop-types';
import { useLocation } from 'react-router-dom';

const HIDDEN_ON = ['/login', '/register'];

// Hides its children (the navbar) on the login and register pages.
const Showhide = ({ children }) => {
  const { pathname } = useLocation();
  return <div>{!HIDDEN_ON.includes(pathname) && children}</div>;
};

Showhide.propTypes = {
  children: PropTypes.node,
};

export default Showhide;
